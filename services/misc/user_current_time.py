from datetime import datetime, timedelta

from services.cache_helpers import get_user_tz
from config import SERVER_TZ


# TODO объединить в один файл с delta_wekday
def current_time(chat_id: int, __format__: str) -> str:
    """
    Функция возврщает текущий день, час.. в соответствии с часовым поясом пользователя
    @param __format__:
    @param chat_id: int - telegram id пользователя
    @return: str - день и час в строковом формате
    """
    tz = get_user_tz(chat_id=chat_id)
    # print(tz)
    now = datetime.now() + timedelta(hours=int(tz)) - timedelta(hours=SERVER_TZ)
    return now.strftime(format=__format__)

datetime.strptime('7:00', '%H:%M')
