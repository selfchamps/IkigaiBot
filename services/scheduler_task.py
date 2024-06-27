import logging
from datetime import timedelta
from typing import Any

from aiogram import Bot
from arq import create_pool

from config import TIMES, POOL_SETTINGS
from keyboards.inline_keyboards import get_like_kb
from keyboards.reply_keyboards import get_menu_kb
from loader import bot
from services import api_helpers
from services.cache_helpers import get_bot_data, get_list_day_tasks, get_day_data_by_chat_id
from services.misc.date_time import check_time
from services.misc.user_current_time import current_time
from services.misc.user_status import list_chat_id_by_status

DAYS = {}


async def pars_tag(data: dict) -> KeyError | dict[str, Any | None]:
    """Функция парсинга ключей(подставляемых значений) в тексте"""
    param = {}
    prompt = data.get('prompt_url')
    deadline = data.get('deadline')
    type_prompt = type(prompt)
    try:
        if type_prompt == list:
            for index, value in enumerate(prompt):
                param.update({f'prompt{index}': value})
        elif type_prompt == str:
            param.update({'prompt': prompt})
        if deadline:
            param.update({'deadline': deadline + ' мин.'})
    except KeyError as e:
        return e
    return param


async def send_msg(ctx, **kwargs):
    bot: Bot = ctx['bot']
    await bot.send_message(**kwargs, parse_mode='HTML')


async def send_task(ctx):
    # TODO по завершеню тестирования удалить логирование там где это более не требуется.
    # Получаем список chat_id пользователей со статуслм 3(active) по API
    chat_id_list = list_chat_id_by_status(status=3, chat_id_list=api_helpers.get_list_chat_id())

    # ---------Логирование--------
    logging.info(msg=f'chat_id_list: {chat_id_list}')

    for chat_id in chat_id_list:

        # Проверяем совоподает ли текущий день с указаным в config, для каждого пльзователя из chat_id_list
        check = check_time(chat_id=chat_id)
        if check:

            # ---------Логирование--------
            logging.info(msg=f"chat_id: {chat_id}, {check}")

            # Список заданий на текущий день)
            list_day_tasks = get_list_day_tasks(chat_id=chat_id)

            # Здесь проверяем соответствует ли время, времени отправки первого задания
            # Если условие выполняется, то дополнительно к первому заданию user получит информацию о дне недели
            if current_time(chat_id=chat_id, __format__='%H:%M') == TIMES:

                # Информация о дне недели
                day_data = get_day_data_by_chat_id(chat_id=chat_id)

                # Отправка сообщения пользователю с информацией о дне недели
                await bot.send_message(chat_id=chat_id, text=day_data['name']['ru'], reply_markup=get_menu_kb())

                # ---------Логирование--------
                logging.info(msg='Информация о текущем дне недели отправлена')

            else:
                print(f" Ткущее время {current_time(chat_id=chat_id, __format__='%H:%M')}, время отправки {TIMES}")

            # проходим по каждому заданию из списка
            for task in list_day_tasks:

                # получаем данные бота из кэша
                bot_data = get_bot_data()

                # получаем время отправки для каждого задания
                dispatch_time = bot_data['tasks'][f'{task}']['dispatch_time']

                # время на выполнение задания
                deadline = bot_data['tasks'][f'{task}']['deadline']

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
