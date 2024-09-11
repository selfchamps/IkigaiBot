import json
import logging
from datetime import datetime

import aioschedule
from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from database.cache.storage import cache
from services.api_service import api
from services.misc.delta_weekday import get_delta_time
from states.user_data_state import UserDataState

router = Router()


async def deadline(message: Message, state: FSMContext):
    deadline = get_delta_time(delta_time=1.0)
    while True:
        current_time = datetime.now()
        if current_time >= deadline:
            await message.answer(text="Время вышло!")
            await state.clear()
            break


@router.message(Command("usr_data_dev"))
async def get_user_data(message: Message) -> None:
    """Выводит данные пользователя в виде json массива с табуляцией. Функция для разработчика."""
    chat_id = message.chat.id
    text = cache.jget(key=chat_id)

    await message.answer(text=json.dumps(text, ensure_ascii=False, indent=4))


#--------Тестовый код---------
async def job_that_executes_once(message: Message):
    # Do some work that only needs to happen once...
    await message.answer(text="Ну все, уроды, время вышло!!!")
    return aioschedule.CancelJob
#--------Тестовый код---------


@router.message(Command("usr_data"))
async def get_user_data(message: Message, state: FSMContext):
    """Выводит данные пользователя. Функция для админов."""
    await message.answer(
        text="Введите номер телефона:\n пример 7912***2211",
    )
    # Устанавливаем пользователю состояние "ввод номера"
    await state.set_state(UserDataState.input_number)

    #--------Тестовый код---------
    # Задание выполняется один раз по таймеру(deadline), должно проверять ответил лы пользователь на задание,
    # если нет, то -1 жизнь, если это была последняя жизнь, то меняем статус на game over и предлагаем купить жизни.

    time = get_delta_time(1)
    aioschedule.every().day.at(time).do(job_that_executes_once, message=message)
    logging.info(msg=time)
    # --------Тестовый код---------



@router.message(UserDataState.input_number)
async def number_entered(message: Message, state: FSMContext):
    number = message.text
    try:
        user_data = api.get('user_profile', {'phone': number})['results'][0]
        await message.answer(
            text='🆔 пользователя: {id}\n'
                 '👤 Ник: {user}\n'
                 '📆 Дата рождения: {date_of_birth}\n'
                 '☎️ Телефон: {phone}\n'
                 '📱 Чат ID: {chat_id}'.format(**user_data)
        )
        await state.clear()
    except IndexError as _ex:
        logging.info(msg=_ex)
        await message.answer(text='Пользователь с таким номером телефона не найден!🙅‍♂️')
