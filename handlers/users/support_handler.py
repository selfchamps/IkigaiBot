import uuid

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.dialogs import btn_text, msg
from config import ADMINS
from database.cache.storage import cache
from handlers.users.menu_handler import handler_cancel
from keyboards.reply_keyboards import get_support_kb
from loader import bot
from services.cache_helpers import get_user_data
from states.user_data_state import UserSupportState

router = Router()


async def send_message_to_admin(msg_id: uuid.UUID, user_chat_id: int, msg_type: str, msg_text: str) -> None:
    await bot.send_message(
        chat_id=ADMINS[0],
        text=msg_type.format(msg_id=msg_id, chat_id=user_chat_id, msg_text=msg_text)
    )


async def update_user_data(chat_id: int, data_key: str, msg_text: str) -> None:
    user_data = get_user_data(chat_id=chat_id)
    user_data.setdefault(data_key, {})[f'{uuid.uuid4()}'] = msg_text
    cache.jset(key=chat_id, value=user_data)


async def send_exception_msg(user_chat_id: int, admin_chat_id: int, exception: Exception) -> None:
    await bot.send_message(chat_id=user_chat_id, text=msg.error_send_admin, reply_markup=get_support_kb())
    await bot.send_message(
        chat_id=admin_chat_id,
        text=msg.exception.format(user_chat_id=user_chat_id, exception=exception),
        parse_mode='MarkdownV2'
    )


@router.message(UserSupportState.trouble)
async def trouble_send(message: Message, state: FSMContext) -> None:
    chat_id = message.from_user.id
    msg_text = message.text

    if msg_text == btn_text.cancel:
        await handler_cancel(message=message, state=state, text=msg.cancel, reply_markup=get_support_kb())
        return

    try:
        await update_user_data(chat_id, 'troubles', msg_text)
        await message.answer(text=msg.contacting_support, reply_markup=get_support_kb())
        await send_message_to_admin(uuid.uuid4(), chat_id, msg.trouble, msg_text)
    except Exception as ex:
        await send_exception_msg(chat_id, ADMINS[0], ex)
    finally:
        await state.clear()


@router.message(UserSupportState.idea)
async def idea_send(message: Message, state: FSMContext) -> None:
    chat_id = message.from_user.id
    msg_text = message.text

    if message.text == btn_text.cancel:
        await handler_cancel(message=message, state=state, text=msg.cancel, reply_markup=get_support_kb())
        return

    try:
        await update_user_data(chat_id, 'ideas', msg_text)
        await message.answer(text=msg.send_idea, reply_markup=get_support_kb())
        await send_message_to_admin(uuid.uuid4(), chat_id, msg.idea, msg_text)
    except Exception as ex:
        await send_exception_msg(chat_id, ADMINS[0], ex)
    finally:
        await state.clear()
