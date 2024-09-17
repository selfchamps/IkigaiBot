from datetime import datetime
from typing import Literal

from database.cache.storage import cache


def get_user_data(chat_id: int) -> dict:
    """Функция возвращает все данные пользователя в виде словаря"""
    return cache.jget(key=chat_id)


def get_user_login(chat_id: int) -> int:
    """Функция login пользователя"""
    return cache.jget(key=chat_id)['login']


def get_user_pass(chat_id: int) -> int:
    """Функция password пользователя"""
    return cache.jget(key=chat_id)['pass']


def get_user_lives(chat_id: int) -> int:
    """Функция возвращает количество пользователя"""
    return cache.jget(key=chat_id)['lives']


def get_user_status(chat_id: int | str) -> int:
    """Функция возвращает статус пользователя"""
    return cache.jget(key=chat_id)['status']


def get_user_tariff(chat_id: int) -> str:
    """Функция возвращает тариф пользователя"""
    return cache.jget(key=chat_id)['tariff']


def get_user_tz(chat_id: int | str) -> str:
    """Функция возвращает часовой пояс пользователя"""
    return cache.jget(key=chat_id)['tz']


# TODO решить как будет определятся язык, внутри функции по chat_id или по параметру lang
def get_description_step(step: str | int, lang) -> str:
    """Метод возвращает текст-описание текущего шага"""
    description_data = cache.jget(key='bot')['data']['intro'][f'{step}']['text'][f'{lang}']
    return description_data


def get_audio_path(step: str | int) -> str | None:
    """Метод возворащает путь к аудио файлу, либо None"""
    audio_path = cache.jget(key='bot')['data']['intro'][f'{step}']['audio_url']
    return audio_path


# TODO изменит функцию после изменения структуры данных
def get_user_step(chat_id: int) -> int:
    """Возвращает текущий шаг пользователя"""
    return cache.jget(key=chat_id)['step']


def get_user_day_by_id(chat_id: int) -> int:
    """Возвращает текущий день прохождения путешествия"""
    return cache.jget(key=chat_id)['day']


# TODO изменит функцию после изменения структуры данных
def get_max_step() -> int:
    """Функция возвращает максимальное количество ступеней во вступительной части бота"""
    return len(cache.jget(key='bot')['data']['intro'])


def get_dispatch_time(task_id: int | str) -> str:
    """Функция возвращает время отправки задания"""
    return cache.jget(key='bot')['data']['tasks'][task_id]['dispatch_time']


def get_deadline_time(task_id: int | str) -> str:
    """Функция возвращает время отведенное на выполнение задания"""
    return cache.jget(key='bot')['data']['tasks'][task_id]['deadline']


def get_list_chat_id() -> list:
    """Функция возвращает список chat_id всех пользователей"""
    list_keys = cache.jkeys()
    return [item for item in list_keys if item != 'bot' and item.find('arq')]


def get_bot_data():
    return cache.jget(key='bot')['data']


def get_user_day(chat_id: int) -> str:
    """Возвращает текущий день прохождения марафона для пользователя"""
    return cache.jget(key=chat_id)["day"]


def get_list_day_tasks(chat_id: int) -> list:
    """Функция возвращает список номеров заданий на текущий день прохождения марафона для конкретного пользователя"""

    # Текущий день прохождения марафона
    day = get_user_day(chat_id=chat_id)
    # Список заданий на текущий день
    list_day_tasks = cache.jget(key="bot")["data"]["days"][f"{day}"]["tasks"]

    return list_day_tasks


def get_day_data(day_id: int) -> dict:
    """Возвращает информацию по идентификатору дня в виде словаря"""
    bot_data = get_bot_data()
    day_data = bot_data['days'][f'{day_id}']

    return day_data


def get_task_by_id(task_id, lang: str = 'ru') -> str:
    """Функция вовзращает текст задания по идентификатору задания"""
    return get_bot_data()['tasks'][task_id]['text'][lang]


def get_day_data_by_chat_id(chat_id: int) -> dict:
    """Функция возвращает словарь данных с информацией о дне прохождения марафона"""
    # Закомментированный код использовать, это когда требуется уникальное описание на каждый день
    # day = get_user_day(chat_id=chat_id)
    day = datetime.now().weekday()
    day_data = get_day_data(day_id=day + 4 if day < 4 else day - 3)

    return day_data


def set_new_user_data(chat_id) -> None:
    """Добавляет данные нового пользователя в кэш"""
    max_step = get_max_step()
    cache.jset(key=chat_id,
               value={
                   "step": 1,
                   "day": 1,
                   "lives": 3,
                   "freezing": 3,
                   "status": 0,
                   "tariff": None,
                   "tz": None,
                   "answers": {},
                   "max_step": max_step,
                   "login": None,
                   "pass": None,
                   "troubles": {},
                   "ideas": {}
               })


ParamValue = Literal["like", "dislike"]


def set_like_dislike(task_id: int | str, param: ParamValue) -> None:
    """Функция записывает в кэш количество лайков и дизлайков"""
    bot_data = cache.jget(key='bot')
    amount = bot_data['data']['tasks'][f'{task_id}'][param]
    bot_data['data']['tasks'][f'{task_id}'].update({param: int(amount) + 1})
    cache.jset(key='bot', value=bot_data)


async def change_user_status(chat_id: int, status: int, user_data: dict | None = None) -> bool | Exception:
    if user_data is None:
        user_data = get_user_data(chat_id)
    try:
        user_data.update({'status': status})
        cache.jset(key=chat_id, value=user_data)
        return True
    except Exception as e:
        return e


ButtonValue = Literal["next", "previous"]


# TODO доработать функцию в соответствии с новой структурой даннх кэша
def next_previous(chat_id: int, value: ButtonValue) -> None:
    user_data = cache.jget(key=chat_id)
    bot_data = cache.jget(key='bot')
    print(bot_data)
    if value == 'previous' and user_data['step'] > 0:
        user_data['step'] -= 1
    # elif value == 'next' and user_data['step'] < user_data['max_step']:
    elif value == 'next' and user_data['step'] < len(bot_data['data']['intro']):
        user_data['step'] += 1

    # user_data['step'] += 1 if value == 'next' else -1
    cache.jset(key=chat_id, value=user_data)
