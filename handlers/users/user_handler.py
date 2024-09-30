"""Module providing a function printing python version."""
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from keyboards.inline_keyboards import get_mian_kb

router = Router()


@router.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    """Handler command /start
    """
    chat_id = message.from_user.id  # считываем id юзера
    first_name = message.chat.first_name  # считываем имя пользователя
    reply_text = f'Привет, {first_name}! Твой чат-id: {chat_id}'

    await message.answer(
        text=reply_text,
        reply_markup=get_mian_kb()
    )


@router.callback_query(F.data == 'ok')
async def cancel_btn(callback: CallbackQuery):
    await callback.answer(text='Нажата кнопочка cancel', show_alert=True)


@router.callback_query(F.data == 'next')
async def next_btn(callback: CallbackQuery):
    """Handler next button
    """
    await callback.message.delete()
