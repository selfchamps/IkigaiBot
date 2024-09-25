import logging
from datetime import datetime, timedelta

from config import SERVER_TZ
from services.api_helpers import get_usr_tz


def get_user_timezone_offset(tz: float) -> float | None:
    """Возвращает смещение часового пояса пользователя относительно SERVER_TZ."""
    try:
        server_tz = float(SERVER_TZ)  # Приведение SERVER_TZ к float
    except (ValueError, TypeError):
        logging.error(f"ERROR_TZ: Invalid SERVER_TZ format, received: {SERVER_TZ}")
        return None

    return tz - server_tz


def current_time(chat_id: int, __format__: str) -> str | None:
    """
    Возвращает текущее время пользователя с учетом его часового пояса.
    @param chat_id: int - telegram id пользователя
    @param __format__: str - формат даты и времени
    @return: str - время в строковом формате или None при ошибке
    """
    tz: float = get_usr_tz(chat_id=chat_id)
    if tz is None:
        return None

    offset: float = get_user_timezone_offset(tz)
    if offset is None:
        return None

    now = datetime.now() + timedelta(hours=offset)
    return now.strftime(format=__format__)
