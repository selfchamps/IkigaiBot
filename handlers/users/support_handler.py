import uuid

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.dialogs import btn_text, msg
from config import ADMINS
from database.cache.storage import cache
from keyboards.reply_keyboards import get_support_kb
from loader import bot
from services.cache_helpers import get_user_data
from states.user_data_state import UserSupportState

router = Router()


@router.message(UserSupportState.trouble)
async def trouble_send(message: Message, state: FSMContext):
    chat_id = message.from_user.id
    msg_text = message.text

    if msg_text == btn_text.cancel:
        await message.answer(text=msg.cancel, reply_markup=get_support_kb())
    else:
        try:
            msg_id = uuid.uuid4()
            user_data = get_user_data(chat_id=chat_id)
            user_data['troubles'].update({f'{msg_id}': msg_text})
            cache.jset(key=chat_id, value=user_data)
            await message.answer(
                text=msg.contacting_support,
                reply_markup=get_support_kb()
            )
            await bot.send_message(
                # chat_id=1748958616,
                chat_id=ADMINS[0],
                text=msg.trouble.format(msg_id=msg_id, chat_id=chat_id, msg_text=msg_text)
            )
        except Exception as _ex:
            await send_exception_msg(user_chat_id=chat_id, admin_chat_id=ADMINS[0], exception=_ex)

    await state.clear()


@router.message(UserSupportState.idea)
async def idea_send(message: Message, state: FSMContext):
    chat_id = message.from_user.id
    msg_text = message.text

    if message.text == btn_text.cancel:
        await message.answer(text=msg.cancel, reply_markup=get_support_kb())
        await state.clear()
    else:
        try:
            msg_id = uuid.uuid4()
            user_data = get_user_data(chat_id=chat_id)
            user_data['ideas'].update({f'{msg_id}': msg_text})
            cache.jset(key=chat_id, value=user_data)
            await message.answer(
                text='',
                reply_markup=get_support_kb()
            )
            await bot.send_message(
                # chat_id=1748958616,
                chat_id=ADMINS[0],
                text=msg.idea.format(msg_id=msg_id, chat_id=chat_id, msg_text=msg_text)
            )
        except Exception as _ex:
            await send_exception_msg(user_chat_id=chat_id, admin_chat_id=ADMINS[0], exception=_ex)

    await state.clear()


async def send_exception_msg(user_chat_id, admin_chat_id, exception) -> None:
    await bot.send_message(chat_id=user_chat_id, text=msg.error_send_admin,
                           reply_markup=get_support_kb())
    # TODO добавить доп.информацию об исключении(chat_id, action...)
    await bot.send_message(chat_id=admin_chat_id,
                           text=msg.exception,
                           parse_mode='MarkdownV2')
