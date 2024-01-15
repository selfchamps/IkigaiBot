from aiogram import F, Router
from aiogram.types import CallbackQuery

from keyboards.reply_keyboards import get_contact_btn
from services.cache_helpers import get_user_status, next_previous
from keyboards.reply_keyboards import pay_btn

router = Router()


@router.callback_query(F.data == 'registration')
async def reg_handler(callback: CallbackQuery) -> None:
    chat_id = callback.message.chat.id
    user_status = get_user_status(chat_id=chat_id)
    # next step
    next_previous(chat_id=chat_id, value="next")
    print(user_status)

    if user_status > 0:
        await callback.message.answer(text='Вы уже проходили процедуру регистрации, поэтому просто нажмите "Далее"',
                                      reply_markup=pay_btn('Перейти к оплате💵'))
    else:
        await callback.message.answer(
            text="Чтобы зарегистрироваться вам необходимо поделиться с ботом, совим <b><i>номером телефона</i></b> ☎️ и <b><i>геолокацией</i></b> 🗺️. "
                 "Номер необходим для процедуры прохождения регистрации, а геолокация для определения вашего часового пояса."
                 "Нажав кнопку поделиться контактами и геолокацией, вы даете свое разрешение на обработку личной информации и "
                 "соглашаетесь с правилами использования бота.",
            reply_markup=get_contact_btn())
