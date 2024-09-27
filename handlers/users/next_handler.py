from aiogram import Router, F, types
from aiogram.utils.markdown import hlink

from bot.dialogs import btn_text, msg
from keyboards.inline_keyboards import next_btn
from keyboards.reply_keyboards import get_contact_btn
from services.api_helpers import get_description_step, get_user_step, next_previous_step
from services.cache_helpers import get_max_step

router = Router()


@router.callback_query(F.data == "next")
async def next_button_handler(callback: types.CallbackQuery):
    """Next button handler
    """
    chat_id = callback.from_user.id
    next_previous_step(chat_id=chat_id, value="next")  # Увеличиваем значение ключа step на 1
    user_step = get_user_step(chat_id=chat_id)
    if user_step is None:
        await callback.message.answer(text=msg.error_start,
                                      reply_markup=types.ReplyKeyboardRemove())

    button = get_contact_btn() if user_step == get_max_step() else next_btn(text=btn_text.next)
    text = get_description_step(step=user_step, lang="ru")

    await callback.message.answer(text=text.format(
        prompt=hlink(title='подсказка', url='https://telegra.ph/Xeon-09-26')),
        reply_markup=button,
        disable_web_page_preview=True)
    await callback.message.delete()
