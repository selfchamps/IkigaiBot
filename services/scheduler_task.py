import logging
from datetime import timedelta
from enum import Enum
from typing import Any, Dict

from aiogram import Bot
from arq import create_pool

from config import TIMES, POOL_SETTINGS
from keyboards.inline_keyboards import get_like_kb
from keyboards.reply_keyboards import get_menu_kb
from loader import bot
from services import api_helpers
from services.api_helpers import get_usr_data, get_user_id, get_user_day, get_list_tasks_for_day
from services.api_service import api
from services.cache_helpers import get_bot_data, get_day_data_by_chat_id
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


async def send_msg(ctx, **kwargs):
    bot: Bot = ctx['bot']
    await bot.send_message(**kwargs, parse_mode='HTML')


async def send_task(ctx):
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
            await send_day_info(chat_id)

        # Обрабатываем каждое задание для текущего пользователя
        for task in list_day_tasks:
            task_data = bot_data['tasks'][str(task)]
            # Отправляем задание только если текущее время совпадает с временем отправки
            if current_time_str != task_data['dispatch_time']:
                continue

            await send_task_message(redis, chat_id, task, task_data)


async def send_day_info(chat_id: int):
    """
    Отправляет информацию о текущем дне пользователю.

    :param chat_id: ID чата пользователя
    """
    day_data = get_day_data_by_chat_id(chat_id=chat_id)
    await bot.send_message(chat_id=chat_id, text=day_data['name']['ru'], reply_markup=get_menu_kb())


async def send_task_message(redis, chat_id: int, task: str, task_data: Dict):
    """
    Формирует и отправляет сообщение с заданием пользователю.

    :param redis: Соединение с Redis
    :param chat_id: ID чата пользователя
    :param task: Номер задания
    :param task_data: Данные задания
    """
    # Парсим теги в тексте задания
    tags = await parse_tags(task_data)
    # Формируем текст сообщения
    text = f'Задание №<b>{task}</b>\n{task_data["text"]["ru"].format(**tags)}'
    # Создаем клавиатуру для ответа
    reply_markup = get_like_kb(task, answer_button=task_data['deadline'] is not None)

                # ---------Логирование--------
                logging.info(msg=f'list_day_tasks: {list_day_tasks}')
                logging.info(msg=f'dispatch_time: {dispatch_time}')

                # получаем текст задания по номеру
                task_bot = bot_data['tasks'][f'{task}']

                # парсим тэги в тексте
                tags = await pars_tag(bot_data['tasks'][f'{task}'])

                # ---------Логирование--------
                logging.info(msg=f'tags: {tags}')

                # Создаем задание на отправку задания пользователю
                if current_time(chat_id=chat_id, __format__="%H:%M") == dispatch_time:
                    redis = await create_pool(POOL_SETTINGS)
                    job = await redis.enqueue_job(
                        function='send_msg',
                        _defer_by=timedelta(seconds=10),  # Время на которое будет отложено выполнение задания
                        chat_id=chat_id,
                        text=f'Задание №<b>{task}</b>\n' + task_bot['text']['ru'].format(**tags),
                        reply_markup=get_like_kb(task, answer_button=False if deadline is None else True)
                    )
                    # ---------Логирование--------
                    logging.info(msg=f"Задание отправлено пользователю! JOB_ID: {job.job_id}")
        else:
            # ---------Логирование--------
            logging.info(
                msg='check_time: текущий день или время не соответствуют указанным в conf.py->TIMES и conf.py->DAYS')
    # ---------Логирование--------
    logging.info(msg='Send_task. Хозяин, система работает, все показатели в норме!')
    # Создаем отложенное задание на отправку сообщения
    job = await redis.enqueue_job(
        function='send_msg',
        _defer_by=timedelta(seconds=10),  # Задержка в 10 секунд перед отправкой
        chat_id=chat_id,
        text=text,
        reply_markup=reply_markup
    )
    logging.info(f"Task {task} sent to chat_id {chat_id}. JOB_ID: {job.job_id}")

