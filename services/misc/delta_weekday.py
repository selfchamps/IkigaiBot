from datetime import datetime
from datetime import timedelta

def get_delta_weekday(weekday: int, start_point: int) -> int:
    """
    Функция возвращает количествно дней до начала марафона
    :param weekday: int - текущий день недели(datetime.now().weekday())
    :param start_point: int - день недели с которого начинается старт марафона(Пн-0, Вт-1...Вс-6)
    """
    if weekday >= start_point:
        return weekday + (6 - weekday)
    return start_point - weekday


def get_delta_time(delta_time: float):
    """
    Функция возвращает разницу времени с учетом временной дельты
    @param current_time: datetime - текущее время
    @param delta_time: int - временная дельта в минутах
    @return: datetime
    """
    time = datetime.now() + timedelta(minutes=delta_time)
    return time.strftime("%H:%M")