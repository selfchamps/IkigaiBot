import datetime

import pytz
from aiogram import F, Router
from aiogram.types import Message
from timezonefinder import TimezoneFinder

from bot.dialogs import msg
from database.cache.storage import cache
from services.cache_helpers import get_user_data

router = Router()


@router.message(F.location)
async def location_handler(message: Message):
    chat_id = message.chat.id

    latitude = message.location.latitude  # широта
    longitude = message.location.longitude  # долгота
    timezone = TimezoneFinder()
    timezone_name = timezone.timezone_at(lng=longitude, lat=latitude)  # получаем название часового пояса (например: Europe/Samara)
    tz = pytz.timezone(timezone_name)
    tz_info = datetime.datetime.now(tz=tz).strftime("%Z")  # получаем смещение по времени (например: +04)
    # tz_info_test = datetime.datetime.now(tz=tz)  # получаем смещение по времени +04

    # Обновляет часовой пояс
    user_data = get_user_data(chat_id)
    user_data.update({'tz': f'{tz_info}'})
    cache.jset(key=chat_id, value=user_data)

    await message.delete()
    # await message.answer(f"Твой часовой пояс: {timezone_name} {tz_info}", reply_markup=ReplyKeyboardRemove())
    await message.answer(msg.time_zone.format(timezone_name=timezone_name, tz_info=tz_info))
