import logging

from aiogram import F, Router
from aiogram.types import CallbackQuery

from bot.dialogs import msg, btn_text
from keyboards.reply_keyboards import get_contact_btn, pay_btn
from services.api_helpers import get_user_status, get_user_id, next_previous_step

router = Router()


@router.callback_query(F.data == 'registration')
async def reg_handler(callback: CallbackQuery) -> None:
    chat_id = callback.message.chat.id
    user_id = get_user_id(chat_id=chat_id)
    user_status = get_user_status(user_id=user_id)
    # next step
    next_previous_step(chat_id=chat_id, value="next")
    logging.info(msg=msg.user_status.format(user_status=user_status))

    if user_status > 0:
        # TODO после тестов доработать или удалить
        await callback.message.answer(text=msg.already_registered, reply_markup=pay_btn(text=btn_text.pay))
    else:
        await callback.message.answer(text=msg.share_contact, reply_markup=get_contact_btn())
    await callback.message.delete()
