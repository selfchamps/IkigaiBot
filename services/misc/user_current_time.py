import logging
from datetime import datetime, timedelta

from config import SERVER_TZ
from services.api_helpers import get_user_id, get_usr_tz


# TODO объединить в один файл с delta_weekday и изменить название функции на current_day
def current_time(chat_id: int, __format__: str) -> str:
    """
    Функция возврщает текущий день, час... в соответствии с часовым поясом пользователя
    @param __format__:
    @param chat_id: int - telegram id пользователя
    @return: str - день и час в строковом формате
    """
    user_id: int = get_user_id(chat_id=chat_id)
    tz: str = get_usr_tz(user_id=user_id)
    # tz = get_user_tz(chat_id=chat_id)
    if tz is not None:
        offset = int(tz) - SERVER_TZ
        now = datetime.now() + timedelta(hours=offset)
        return now.strftime(format=__format__)
    else:
        logging.error(msg=f"ERROR_TZ: user-{chat_id} timezone is None")
