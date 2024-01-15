from aiogram.utils.keyboard import ReplyKeyboardBuilder, ReplyKeyboardMarkup
from aiogram.types import KeyboardButton


def get_main_menu_keyboard() -> ReplyKeyboardMarkup:
    """Main menu keyboard"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="Жизни"),
        KeyboardButton(text="Геолокация", request_location=True)
    )
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)


def get_contact_btn() -> ReplyKeyboardMarkup:
    """Registration button"""
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text='Отправить свой контакт ☎️', request_contact=True),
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
