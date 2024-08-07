from datetime import datetime
from datetime import timedelta


def get_delta_weekday(weekday: int, start_point: int) -> int:
    """
    Функция возвращает количествно дней до начала путешествия
    :param weekday: int - текущий день недели(datetime.now().weekday())
    :param start_point: int - день недели с которого начинается старт марафона(Пн-0, Вт-1...Вс-6)
    """
    if weekday > start_point:
        return weekday + (6 - weekday)
    return start_point - weekday


def get_delta_time(__format: str = "%Y %m %d %H:%M", **kwargs):
    """
    Функция возвращает разницу времени с учетом временной дельты
    @param __format: str
    @param kwargs: dict - временная дельта в минутах
    @return: datetime
    Example: get_delta_time(delta_time=4, __format="%H:%M")
    """
    time = datetime.now() + timedelta(**kwargs)
    return time.strftime(format=__format)
