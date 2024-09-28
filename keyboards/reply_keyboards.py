from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, ReplyKeyboardMarkup

from bot.dialogs import btn_text


def get_menu_kb() -> ReplyKeyboardMarkup:
    """Main menu button"""
    builder = ReplyKeyboardBuilder()
    builder.row(KeyboardButton(text="Главное меню"))
    return builder.as_markup(resize_keyboard=True)


def get_main_menu_kb() -> ReplyKeyboardMarkup:
    """Main menu keyboard"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="Профиль 👤"),
        KeyboardButton(text="Настройки ⚙️"),
        KeyboardButton(text="Поддержка ⁉️"),
    )
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True)


def get_settings_kb() -> ReplyKeyboardMarkup:
    """Setting menu keyboard"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="Часовой пояс 📍", request_location=True, one_time_keyboard=True),
        KeyboardButton(text="В главное меню ⬅️"),
    )
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def get_info_kb() -> ReplyKeyboardMarkup:
    """Information menu keyboard"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="Личный кабинет 🪪"),
        KeyboardButton(text="Колесо баланса 🎡"),
        KeyboardButton(text="Жизни ❤️"),
        KeyboardButton(text="Мои ответы 💬"),
        KeyboardButton(text="В главное меню ⬅️"),
    )
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def get_support_kb() -> ReplyKeyboardMarkup:
    """Support menu keyboard"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="Сообщить о проблеме 😱‍"),
        KeyboardButton(text="Поделиться идеей 💡"),
        KeyboardButton(text="В главное меню ⬅️")
    )
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def get_contact_btn() -> ReplyKeyboardMarkup:
    """Registration button"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text=btn_text.share_contact, request_contact=True),
        # KeyboardButton(text='Отправить свою локацию 🗺️', request_location=True)
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def pay_btn(text: str) -> ReplyKeyboardMarkup:
    """Pay button"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text=text),
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def cancel_btn() -> ReplyKeyboardMarkup:
    """Cancel button"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text='Отмена')
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def cancel_btn_with_icon() -> ReplyKeyboardMarkup:
    """Cancel button"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text='Отмена ❎')
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def buy_life_btn() -> ReplyKeyboardMarkup:
    """Buy life button"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text='Купить жизнь'),
        KeyboardButton(text='В главное меню ⬅️')
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)
