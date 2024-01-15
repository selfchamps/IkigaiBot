import logging
import time
from typing import List, Any, Dict

import aioschedule
import asyncio

from aiogram import Bot

from loader import bot
from database.cache.storage import cache
from services.api_service import api
from services.cache_helpers import get_user_data, change_user_status, get_list_chat_id, get_user_status, get_bot_data
from datetime import datetime
from config import TIMES, DAYS, START_DAY
from keyboards.inline_keyboards import get_like_kb

users = [929767548, 1748958616]


async def send_message(chat_id: int, text: str) -> None:
    await bot.send_message(chat_id=chat_id, text=text)


# Задание - обновление данных в БД
def job_update_bot() -> None:
    value = api.get('bot_data/SunRiser')
    cache.jset(key='bot', value=value)


# TODO доработать метод, так что бы обновлялись данные всех пользователей
# Задание - обновляет данные пользователей
async def job_update_user() -> None:
    value = api.get('user_data', params={'user_id': 103})
    cache.jset(key=users[0], value=value['results'][0])
    print(value['results'][0])


async def schedule_msg() -> None:
    count = 1
    logging.info('Run scheduler')  # Для теста
    while True:
        current_day = datetime.now().strftime('%A')
        current_time = datetime.now().strftime('%H:%M')

        if current_day in DAYS and current_time in TIMES:
            for user_id in users:
                await send_message(user_id, f'Задание №{count}')
                count += 1

        await asyncio.sleep(60)  # Check every minute


# TODO переименовать функцию,
async def check_user_status() -> None:
    while True:
        list_chat_id = get_list_chat_id()
        for chat_id in list_chat_id:
            if get_user_status(chat_id=chat_id) == 2 and datetime.now().weekday() == START_DAY:
                await change_user_status(
                    chat_id=chat_id,
                    user_data=get_user_data(chat_id),
                    status=3
                )
        await asyncio.sleep(60)


from services.misc.user_current_time import current_time


async def start_marathon() -> None:
    """Метод отвечает за начало марафона, проеряет пользователей со статусом 2(paid) и в пятницу по времени
    пользователя мняет статус на 3(activ)"""
    while True:
        list_chat_id = get_list_chat_id()
        for chat_id in list_chat_id:
            user_data = get_user_data(chat_id=chat_id)
            if user_data['status'] == 2 and current_time(chat_id=chat_id, __format__='%A') == START_DAY:
                await change_user_status(
                    chat_id=chat_id,
                    user_data=user_data,
                    status=3
                )
                await bot.send_message(chat_id=chat_id,
                                       text='Марафон начался! Сегодня вы получите свое первое задание.')
        await asyncio.sleep(60)


async def __pars(data: dict) -> KeyError | dict[str, Any | None]:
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


async def task() -> None:
    logging.info('Run scheduler')  # Для теста
    while True:
        list_chat_id = get_list_chat_id()
        for chat_id in list_chat_id:
            day = current_time(chat_id=chat_id, __format__='%A')
            print(day)
            time = current_time(chat_id=chat_id, __format__='%H:%M')
            print(time)

            if day in DAYS and time in TIMES:
                print("чат", chat_id)
                task_bot = cache.jget(key='bot')['data']['tasks']
                await send_message(chat_id=chat_id, text=task_bot['1']['text']['ru'])

        await asyncio.sleep(60)  # Check every minute


async def test1():
    list_chat_id = get_list_chat_id()
    for chat_id in list_chat_id:
        user_data = get_user_data(chat_id=chat_id)
        if user_data['status'] == 2 and current_time(chat_id=chat_id, __format__='%A') == START_DAY:
            await change_user_status(
                chat_id=chat_id,
                user_data=user_data,
                status=3
            )
            await bot.send_message(chat_id=929767548,
                                   text='Test1. Хозяин, я сменил ваш статус, теперь вы участник марафона!')
    # logging.info(msg='Test1. Привет хозяин!')



async def send_task():
    # список id всех пользователей
    list_chat_id = get_list_chat_id()
    for chat_id in list_chat_id:
        print(f'status: {get_user_status(chat_id)}')
        if get_user_status(chat_id=chat_id) == 3:

            # Текущее время пользователя с учетом часового пояса
            current_day = current_time(chat_id=chat_id, __format__='%A')
            print(f'current_day: {current_day}')

            time = current_time(chat_id=chat_id, __format__='%H:%M')
            print(f'current_time: {time}')

            if current_day in DAYS and time in TIMES:
                print("chat_id: ", chat_id)
                # Текущий день прохождения марафона
                day = cache.jget(key=chat_id)['day']

                # Список заданий на текущий день
                list_day_tasks = cache.jget(key='bot')['data']['days'][f'{day}']['tasks']

                if time == "23:40":
                    # Информация о дне недели
                    bot_data = get_bot_data()
                    planet = bot_data['days'][f'{day}']['planet']['ru']
                    name = bot_data['days'][f'{day}']['name']['ru']

                    await send_message(chat_id=chat_id, text=name)
                    await bot.send_animation(chat_id=chat_id,
                                             animation="https://media.giphy.com/media/l0MYB89UFsVqLY5oc/giphy.gif",
                                             caption=planet)

                for task in list_day_tasks:
                    # Время рассылки задания
                    bot_data = get_bot_data()
                    dispatch_time = bot_data['tasks'][f'{task}']['dispatch_time']
                    print(f'list_day_tasks: {list_day_tasks}')
                    print(f'dispatch_time: {dispatch_time}')
                    task_bot = bot_data['tasks'][f'{task}']
                    param = await __pars(bot_data['tasks'][f'{task}'])
                    print(f'tags: {param}')

                    if "6:00" == dispatch_time:
                        await bot.send_message(chat_id=chat_id,
                                               text=f'Задание №<b>{task}</b>\n' + task_bot['text']['ru'].format(**param),
                                               reply_markup=get_like_kb(task))
                    print('--------------------------------------------------------------------------------------------')

    # await bot.send_message(chat_id=929767548, text='Test2. Хозяин, система работает, все показатели в норме!')
    logging.info(msg='Send_task. Хозяин, система работает, все показатели в норме!')


async def schedule_task() -> None:
    # await aioschedule.run_pending()
    # aioschedule.every().day.at("00:45").do(job_update_user)
    # aioschedule.every().day.at("07:05").do(start_marathon)
    # aioschedule.every().day.at("07:24").do(task)
    # aioschedule.every(30).minutes.do(test1)
    aioschedule.every().minute.do(send_task)

    while True:
        await aioschedule.run_pending()
        await asyncio.sleep(1)


async def on_startup() -> None:
    scheduler_task = asyncio.create_task(schedule_task())
    await scheduler_task

# # Запуск расписания
# asyncio.run(on_startup())
