"""Module providing a function printing python version."""
from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardMarkup

from bot.dialogs import btn_text
from services.misc.my_callback_data import MyCallback


def get_mian_kb() -> InlineKeyboardMarkup:
    """Main menu keyboard"""
    builder = InlineKeyboardBuilder()
    builder.add(
        InlineKeyboardButton(text=btn_text.ok, callback_data='ok'),
        InlineKeyboardButton(text=btn_text.cancel, callback_data='cancel')
    )
    builder.adjust(2)
    return builder.as_markup()


def answer_btn(callback) -> InlineKeyboardButton:
    """Answer question button """
    answer_btn = InlineKeyboardButton(text=btn_text.answer, callback_data=callback)
    return answer_btn


def get_like_kb(task_id, answer_button: bool = True) -> InlineKeyboardMarkup:
    """Keyboard of likes and dislikes"""
    builder = InlineKeyboardBuilder()
    builder.add(
        InlineKeyboardButton(text='👍', callback_data=MyCallback(action='like', data=task_id).pack()),
        InlineKeyboardButton(text='👎', callback_data=MyCallback(action='dislike', data=task_id).pack())
    )
    builder.add(answer_btn(callback='answer')) if answer_button else None
    builder.adjust(2)
    return builder.as_markup()


def next_btn(text: str) -> InlineKeyboardMarkup:
    """Next button"""
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text=text, callback_data="next"))
    return builder.as_markup()


def reg_btn(text: str) -> InlineKeyboardMarkup:
    """Registration button"""
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text=text, callback_data="registration"))
    return builder.as_markup()


def pay_btn(text: str) -> InlineKeyboardMarkup:
    """Pay button"""
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text=text, callback_data="pay"))
    return builder.as_markup()


def redirect_account_btn() -> InlineKeyboardMarkup:
    """Redirect to account"""
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text=btn_text.account, url='http://sunriser.ru/accounts/login/'))
    return builder.as_markup()


def redirect_wheel_btn() -> InlineKeyboardMarkup:
    """Redirect to balance wheel"""
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text=btn_text.wheel, url='http://sunriser.ru/wheel/'))
    return builder.as_markup()
