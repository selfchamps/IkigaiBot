from services.api_service import api


def get_profile_data(chat_id: int) -> dict:
    profile_data = api.get(endpoint=f'user_profile/{chat_id}')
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
    """Метод возвращает часовой пояс пользователя в формате str. Пример: '+04'"""
    timezone = get_profile_data(chat_id=chat_id)['timezone']
    return timezone
