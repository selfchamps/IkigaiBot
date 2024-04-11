import uuid

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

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

    if msg_text == 'Отмена':
        await message.answer(text='Ты отменил(а) действие.', reply_markup=get_support_kb())
    else:
        try:
            msg_id = uuid.uuid4()
            user_data = get_user_data(chat_id=chat_id)
            user_data['troubles'].update({f'{msg_id}': msg_text})
            cache.jset(key=chat_id, value=user_data)
            await message.answer(
                text='Твое обращение приянто, свяжемся с тобой в ближайшее время.',
                reply_markup=get_support_kb()
            )
            await bot.send_message(
                # chat_id=1748958616,
                chat_id=ADMINS[0],
                text=f'🚨<b><i><u>Trouble</u></i></b>🚨\n\n'
                     f'#️<b><i><u>Номер обращения:</u></i></b> {msg_id}\n\n'
                     f'🆔  <b><i><u>Чат id:</u></i></b> {chat_id}\n\n'
                     f'💬 <b><i><u>Текст обрщения:</u></i></b>\n{msg_text}'
            )
        except Exception as _ex:
            await send_exception_msg(admin_chat_id=ADMINS[0], exception=_ex)

    await state.clear()


@router.message(UserSupportState.idea)
async def idea_send(message: Message, state: FSMContext):
    chat_id = message.from_user.id
    msg_text = message.text

    if message.text == 'Отмена':
        await message.answer(text='Ты отменил(а) действие.', reply_markup=get_support_kb())
        await state.clear()
    else:
        try:
            msg_id = uuid.uuid4()
            user_data = get_user_data(chat_id=chat_id)
            user_data['ideas'].update({f'{msg_id}': msg_text})
            cache.jset(key=chat_id, value=user_data)
            await message.answer(
                text='Благодарим за обращение! Твои идеи, предложения и замечания для нас очень важны и не останутся без внимания.',
                reply_markup=get_support_kb()
            )
            await bot.send_message(
                # chat_id=1748958616,
                chat_id=ADMINS[0],
                text=f'💡 <b><i><u>Idea</u></i></b>💡\n\n'
                     f'#️ <b><i><u>Номер обращения:</u></i></b> {msg_id}\n\n'
                     f'🆔 <b><i><u>Чат id:</u></i></b> {chat_id}\n\n'
                     f'💬 <b><i><u>Текст обрщения:</u></i></b>\n{msg_text}'
            )
        except Exception as _ex:
            await send_exception_msg(admin_chat_id=ADMINS[0], exception=_ex)

    await state.clear()


async def send_exception_msg(admin_chat_id, exception):
    await bot.send_message(chat_id=admin_chat_id, text='Ой, что-то пошло не так, попробуйте повторить действие позже',
                           reply_markup=get_support_kb())
    # TODO добавить доп.информацию об исключении(chat_id, action...)
    await bot.send_message(chat_id=admin_chat_id, text=f'⚠️ Ошибка отпрвки сообщений: ```code {exception}```',
                           parse_mode='MarkdownV2')
