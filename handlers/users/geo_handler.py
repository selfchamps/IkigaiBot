import logging
from datetime import datetime
from zoneinfo import ZoneInfo

from aiogram import F, Router
from aiogram.types import Message
from timezonefinder import TimezoneFinder

from bot.dialogs import msg
from services.api_helpers import get_user_data, get_user_id
from services.api_service import api

router = Router()


async def update_user_timezone(chat_id: int, timezone_offset: str) -> None:
    """Обновляет часовой пояс пользователя в БД"""
    user_id = get_user_id(chat_id=chat_id)
    user_data = get_user_data(user_id=user_id)
    user_data['data'].update({'tz': timezone_offset})
    api.patch(endpoint=f'user_data/{user_id}', data=user_data)


async def send_timezone_message(message: Message, timezone_name: str, timezone_offset: str) -> None:
    """Отправляет сообщение с обновленной информацией о часовом поясе"""
    await message.delete()
    await message.answer(msg.time_zone.format(timezone_name=timezone_name, timezone_offset=timezone_offset))


@router.message(F.location)
async def location_handler(message: Message):

    chat_id = message.chat.id
    latitude = message.location.latitude
    longitude = message.location.longitude

    try:
        timezone_finder = TimezoneFinder()
        timezone_name = timezone_finder.timezone_at(lng=longitude, lat=latitude)
        tz = ZoneInfo(timezone_name)
        timezone_offset = str(datetime.now(tz=tz).utcoffset().total_seconds() / 3600)

        await update_user_timezone(chat_id=chat_id, timezone_offset=timezone_offset)
        await message.delete()
        await message.answer(msg.time_zone.format(timezone_name=timezone_name, timezone_offset=timezone_offset))
    except ValueError as e:
        logging.error(f"ValueError(TimeZone): {e}")
        await message.answer("Не удалось определить ваш часовой пояс. Попробуйте позже.")
    except RuntimeError as e:
        logging.error(f"RuntimeError(TimeZone): {e}")
        await message.answer("Возникла ошибка при обработке вашего местоположения. Попробуйте позже.")
