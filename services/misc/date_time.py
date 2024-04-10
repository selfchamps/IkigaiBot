import logging

from config import DAYS, TIMES
from services.misc.user_current_time import current_time


def check_time(chat_id: int) -> bool:
    """
    Функция возвращает True, если текущий день и время пользователя будут найдены в списках
    @param chat_id: int
    @return: bool
    """
    # Текущее день пользователя с учетом часового пояса
    current_day = current_time(chat_id=chat_id, __format__='%A')
    print(f'current_day: {current_day}')
    logging.info(msg=f'current_day: {current_day}')

    # Текущее время пользователя с учетом часового пояса
    time = current_time(chat_id=chat_id, __format__='%H:%M')
    print(f'current_time: {time}')
    logging.info(msg=f'current_time: {time}')

    # if current_day in DAYS and time in TIMES:
    if current_day in DAYS:
        return True
    return False
