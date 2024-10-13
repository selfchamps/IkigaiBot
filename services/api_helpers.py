import logging
from datetime import datetime
from typing import Literal

from config import BOT_DATA
from services.api_service import api


def get_bot_data() -> dict:
    return api.get(endpoint=BOT_DATA)['data']


def get_task_by_id(task_id: str, lang: str = 'ru') -> str:
    return get_bot_data()['tasks'][f'{task_id}']['text'][lang]


def get_day_description(day_id: int, lang: str = "ru") -> str:
    return get_bot_data()['days'][f'{day_id}']['description'][lang]


def get_day_image(day_id: int) -> str:
    return get_bot_data()['days'][f'{day_id}']['image_url']


def get_list_chat_id() -> list[int]:
    """Функция возвращает список chat_id пользователей"""
    pagination: int = 1
    list_chat_id: list = []
    while True:
        list_profile_data: dict = api.get(endpoint='user_profile', params={'page': pagination})
        for profile_data in list_profile_data['results']:
            if profile_data['chat_id'] and profile_data['chat_id'] is not None:
                list_chat_id.append(profile_data['chat_id'])
        if list_profile_data['next'] is not None:
            pagination += 1
        else:
            break
    return list_chat_id


def get_profile_data(chat_id: int) -> dict | bool:
    profile_data = api.get(endpoint='user_profile', params={'chat_id': chat_id})['results'][0]
    return profile_data


def get_user_id(chat_id: int) -> int:
    """Метод возвращает идентификатор пользователя в БД, в формате int"""
    user_id = get_profile_data(chat_id=chat_id)['user']
    return user_id


def get_user_birthday(chat_id: int) -> str | bool:
    """Метод возвращает день рождения пользователя в формате "YY-MM-DD\""""
    user_birthday = get_profile_data(chat_id=chat_id)['date_of_birth']
    return user_birthday


def get_user_phone(chat_id: int) -> str:
    """Метод возвращает номер телефона в виде строки, в формате '+7912....11'"""
    user_phone = get_profile_data(chat_id=chat_id)['phone']
    return user_phone


# TODO добавить поле timezone для модели UserProfile на backend
def get_user_tz(chat_id: int) -> str | bool:
    """Метод возвращает часовой пояс пользователя в формате str. Пример: '+4.0'"""
    timezone = get_profile_data(chat_id=chat_id)['tz']
    return timezone


def get_usr_tz(chat_id: int) -> float | None:
    """Функция возвращает часовой пояс пользователя. Example: '+4.0'"""
    user_id = get_user_id(chat_id=chat_id)
    user_tz = get_user_data(user_id=user_id)['data']['tz']

    if user_tz is None:
        logging.error(f"ERROR_TZ: User-{chat_id} timezone is None")
        return None

    try:
        result = float(user_tz)
    except (ValueError, TypeError):
        logging.error(f"ERROR_TZ: Invalid user_tz format for user-{chat_id}, received: {user_tz}")
        return None

    return result


def get_user_data(user_id: int) -> dict | bool:
    user_data = api.get(endpoint=f'user_data', params={'user_id': {user_id}})['results'][0]
    return user_data


def get_user_step(chat_id: int) -> int:
    """Возвращает текущий шаг пользователя"""
    user_id = get_user_id(chat_id=chat_id)
    user_step = get_user_data(user_id=user_id)['data']['step']
    return user_step


def get_user_day(user_id: int) -> int:
    user_day = get_user_data(user_id=user_id)['data']['day']
    return user_day


def get_user_lives(chat_id: int) -> int:
    user_lives = get_user_data(user_id=get_user_id(chat_id))['data']['lives']
    return user_lives


def get_user_freezing():
    pass


def get_user_status(user_id: int) -> int:
    """Функция возвращает статус пользователя"""
    status = get_user_data(user_id=user_id)['data']['status']
    return status


def get_user_tariff(chat_id: int) -> str:
    user_id = get_user_id(chat_id=chat_id)
    return get_user_data(user_id=user_id)['data']['tariff']



def get_user_answers(user_id: int) -> dict:
    """
    Функция возвращает список ответов пользователя в формате словаря
    Example: {"1": "one", "2": "two"}
    """
    user_answers = get_user_data(user_id=user_id)['answers']
    return user_answers


def get_list_tasks_for_day(chat_id: int) -> list:
    """Функция возвращает список заданий пользователя на текущий день(user_day)"""
    user_id = get_user_id(chat_id=chat_id)
    user_day = get_user_day(user_id=user_id)
    return get_bot_data()['days'][f'{user_day}']['tasks']

def get_user_max_step():
    pass


def get_day_data(day_id: int) -> dict:
    """Функция возвращает словарь данных с информацией о дне прохождения марафона"""
    day_data = get_bot_data()['days'][f'{day_id}']
    return day_data


def get_day_data_by_chat_id(chat_id: int) -> dict:
    """Функция возвращает словарь данных с информацией о дне прохождения марафона"""
    # Закомментированный код использовать, это когда требуется уникальное описание на каждый день
    # day = get_user_day(chat_id=chat_id)
    day = datetime.now().weekday()
    day_data = get_day_data(day_id=day + 4 if day < 4 else day - 3)
    return day_data


def get_description_step(step: str | int, lang: str) -> str:
    """Метод возвращает текст-описание текущего шага"""
    description_data = get_bot_data()['intro'][f'{step}']['text'][f'{lang}']
    return description_data


def get_audio_path(step: str | int) -> str | None:
    """Метод возворащает путь к аудио файлу, либо None"""
    audio_path = get_bot_data()['intro'][f'{step}']['audio_url']
    return audio_path


def set_user_data(user_id: int, user_data: dict) -> None:
    """Функция записывает данные пользователя в БД"""
    api.patch(endpoint=f'user_data/{user_id}', data=user_data)


def set_like_dislike(task_id: int | str, param: Literal["like", "dislike"]) -> None:
    """Функция записывает количество лайков и дизлайков"""
    tasks_data = get_bot_data()['tasks']
    reaction_cont = int(tasks_data[f'{task_id}'][param]) + 1
    tasks_data[f'{task_id}'].update({param: f'{reaction_cont}'})
    api.patch(endpoint=BOT_DATA, data={'data': {'tasks': tasks_data}})


ButtonValue = Literal["next", "previous"]


def next_previous_step(chat_id: int, value: ButtonValue) -> None:
    """Записывает обновленное значение ключа step в БД"""
    user_id = get_user_id(chat_id=chat_id)
    user_data = get_user_data(user_id=user_id)['data']
    change_data = _update_step(user_data, value)
    set_user_data(user_id=user_id, user_data={'data': change_data})


def _update_step(user_data: dict, value: ButtonValue) -> dict:
    """обновляет значение ключа step в словаре user_data в зависимости от значения value"""
    if value == 'previous' and user_data['step'] > 0:
        user_data['step'] -= 1
    elif value == 'next' and user_data['step'] < len(get_bot_data()['intro']):
        user_data['step'] += 1
    return user_data
