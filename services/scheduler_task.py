import logging
from datetime import timedelta
from enum import Enum
from typing import Any, Dict

from aiogram import Bot
from aiogram.types import FSInputFile
from arq import create_pool

from config import TIMES, POOL_SETTINGS
from keyboards.inline_keyboards import get_like_kb
from keyboards.reply_keyboards import get_menu_kb
from loader import bot
from services import api_helpers
from services.api_helpers import get_bot_data, get_day_image
from services.api_helpers import get_user_data, get_user_id, get_user_day, get_list_tasks_for_day, get_day_description
from services.api_service import api
from services.cache_helpers import set_weekday, get_weekday
from services.misc.date_time import check_time
from services.misc.user_current_time import current_time
from services.misc.user_status import list_chat_id_by_status

DAYS: Dict[int, str] = {}  # Словарь для хранения номера текущего дня для каждого пользователя


class DataKeys(Enum):
    PROMPT_URL = 'prompt_url'
    DEADLINE = 'deadline'


async def parse_tags(data: dict) -> dict[str, Any | None]:
    """
    Функция парсинга ключей (подставляемых значений) в тексте
    """
    param = {}
    prompt = data.get(DataKeys.PROMPT_URL.value)
    deadline = data.get(DataKeys.DEADLINE.value)

    # Тип prompt может быть либо строкой, либо списком
    if isinstance(prompt, list):
        # Если prompt - список, то перебираем его и добавляем в param
        for index, value in enumerate(prompt):
            param[f'{DataKeys.PROMPT_URL.value}{index}'] = value
    elif isinstance(prompt, str):
        # Если prompt - строка, то добавляем ее в param
        param[DataKeys.PROMPT_URL.value] = prompt

    # Если deadline не пустой, то добавляем его в param
    if deadline:
        param[DataKeys.DEADLINE.value] = f'{deadline} мин.'

    # Возвращаем param, даже если он пустой
    return param


async def send_img(ctx, path: str, **kwargs) -> None:
    bot: Bot = ctx['bot']
    photo = FSInputFile(path=path)
    await bot.send_photo(**kwargs, photo=photo, protect_content=True)


async def send_msg(ctx, **kwargs) -> None:
    bot: Bot = ctx['bot']
    await bot.send_message(**kwargs, parse_mode='HTML', protect_content=True)


async def user_answer(ctx, chat_id: int, task_id: int, text_answer: str) -> None:
    """
    Обновляет ответ пользователя в базе данных.
    """
    user_id = get_user_id(chat_id=chat_id)
    user_data = get_user_data(user_id=user_id)
    user_data['data']['answers'].update({task_id: text_answer})
    api.patch(endpoint=f'user_data/{user_id}', data=user_data)


async def send_task(ctx) -> None:
    """
    Основная функция для отправки заданий пользователям.
    Обрабатывает список активных пользователей и отправляет им задания согласно расписанию.
    """
    # Получаем список активных пользователей (со статусом 3)
    chat_id_list = list_chat_id_by_status(status=3, chat_id_list=api_helpers.get_list_chat_id())

    # Получаем данные бота и создаем соединение с Redis один раз для оптимизации
    bot_data = get_bot_data()
    redis = await create_pool(POOL_SETTINGS)

    for chat_id in chat_id_list:
        # Проверяем, соответствует ли текущий день расписанию для данного пользователя
        if not check_time(chat_id=chat_id):
            continue

        current_time_str = current_time(chat_id=chat_id, __format__='%H:%M')
        list_day_tasks = get_list_tasks_for_day(chat_id=chat_id)

        # Отправляем информацию о дне, если сейчас время первого задания
        if current_time_str == TIMES:
            await send_day_info(redis=redis, chat_id=chat_id)

        # Обрабатываем каждое задание для текущего пользователя
        for task in list_day_tasks:
            task_data = bot_data['tasks'][str(task)]

            # Отправляем задание только если текущее время совпадает с временем отправки
            if current_time_str != task_data['dispatch_time']:
                continue

            await send_task_message(redis=redis, chat_id=chat_id, task=task, task_data=task_data)


async def send_day_info(redis, chat_id: int, **kwargs) -> None:
    """
    Отправляет информацию о текущем дне пользователю.

    :param redis: Соединение с Redis
    :param chat_id: ID чата пользователя
    """
    day_id = int(current_time(chat_id=chat_id, __format__="%w"))
    description = get_day_description(day_id=day_id)
    path = get_day_image(day_id=day_id)

    if path is None:
        # Создаем отложенное задание на отправку текстового сообщения
        await redis.enqueue_job(
            function='send_msg',
            _defer_by=timedelta(seconds=10),  # Задержка в 10 секунд перед отправкой
            chat_id=chat_id,
            text=description,
            reply_markup=get_menu_kb(),
            **kwargs
        )
    else:
        # Создаем отложенное задание на отправку сообщения с изображением
        await redis.enqueue_job(
            function='send_img',
            _defer_by=timedelta(seconds=10),  # Задержка в 10 секунд перед отправкой
            chat_id=chat_id,
            path=path,
            caption=description,
            parse_mode='HTML',
            reply_markup=get_menu_kb(),
            **kwargs
        )


async def send_task_message(redis, chat_id: int, task: str, task_data: Dict, **kwargs) -> None:
    """
    Формирует сообщение и создает задание на отправку пользователю.

    :param redis: Соединение с Redis
    :param chat_id: ID чата пользователя
    :param task: Номер задания
    :param task_data: Данные задания
    """
    # url изображения
    path = task_data["image_url"]
    # Парсим теги в тексте задания
    tags = await parse_tags(task_data)
    # Формируем текст сообщения
    text = f'Задание №<b>{task}</b>\n\n{task_data["text"]["ru"].format(**tags)}'
    # Создаем клавиатуру для ответа
    reply_markup = get_like_kb(task, answer_button=task_data['deadline'] is not None)

    if path is None:
        # Создаем отложенное задание на отправку сообщения
        job = await redis.enqueue_job(
            function='send_msg',
            _defer_by=timedelta(seconds=10),  # Задержка в 10 секунд перед отправкой
            chat_id=chat_id,
            text=text,
            reply_markup=reply_markup,
            **kwargs
        )
        logging.info(f"Task {task} sent to chat_id {chat_id}. JOB_ID: {job.job_id}")
    else:
        # Создаем отложенное задание на отправку сообщения с изображением
        job = await redis.enqueue_job(
            function='send_img',
            _defer_by=timedelta(seconds=10),  # Задержка в 10 секунд перед отправкой
            chat_id=chat_id,
            path=path,
            caption=text,
            parse_mode='HTML',
            reply_markup=reply_markup,
            **kwargs
        )
        logging.info(f"Image {path.split("/")[-1]} sent to chat_id {chat_id}. JOB_ID: {job.job_id}")


async def next_day(ctx) -> None:
    list_chat_id = list_chat_id_by_status(status=3, chat_id_list=api_helpers.get_list_chat_id())

    for chat_id in list_chat_id:
        user_id = get_user_id(chat_id=chat_id)
        day = get_user_day(user_id=user_id)
        current_day = current_time(chat_id=chat_id, __format__='%w')

        # Проверка на последний день путешествия
        if day <= 30:
            # тут все понятно
            if not (chat_id in DAYS):
                # Добавляем в словарь DAYS пару {chat_id: current_day}
                DAYS.update({chat_id: current_time(chat_id=chat_id, __format__='%w')})
                await bot.send_message(chat_id=929767548,
                                       text=f"NEXT_DAY: в список добавлен пользователь {chat_id}: {DAYS[chat_id]}")

            # Если условие истинно, то обновляем значение ключа day пользователя на (day += 1)
            elif int(last_day) != int(current_day):
                try:
                    # Данные пользователя
                    user_data = get_user_data(user_id=user_id)

                    # Увеличиваем день на +1
                    user_data['data'].update({'day': day + 1})

                    # Обновляем данные пользователя
                    api.patch(endpoint=f'user_data/{user_id}', data=user_data)

                    # Обновляем данные пользователя в кэше
                    DAYS.update({chat_id: current_day})

                    logging.info(msg=f"NEXT_DAY: {chat_id} данные обновлены")

                except Exception as _ex:
                    logging.info(msg=f"NEXT_DAY: не удалось обновить данные пользователя. ERROR: {_ex}")
