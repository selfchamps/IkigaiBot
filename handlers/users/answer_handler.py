import json
import logging
from datetime import datetime

from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from database.cache.storage import cache
from services.cache_helpers import get_user_status, get_dispatch_time, get_user_data

router = Router()


@router.message(F.reply_to_message.text.find('Задание №') == 0)
async def answer(message: Message):
    entities = message.reply_to_message.entities
    task_text = message.reply_to_message.text
    task_text_html = message.reply_to_message.html_text
    chat_id = message.chat.id
    text_msg = message.text

    try:
        logging.info(msg=task_text)
        task_id = entities[0].extract_from(task_text)
        await message.answer(text=f"Ответ на задание номре: {task_id}, принят!")

        user_data = get_user_data(chat_id=chat_id)
        user_data['answers'].update({task_id: text_msg})
        await message.answer(text=json.dumps(user_data, ensure_ascii=False, indent=4))
        cache.jset(key=chat_id, value=user_data)

        # смена статуса (отмечает галочкой сообщения на которые был получен ответ)
        await message.reply_to_message.edit_text(f"\U00002705 {task_text_html}")
    except TypeError as _ex:
        await message.answer(text="Все хуйня, давай по новой!")
        logging.exception(_ex)

    # chat_id = message.chat.id
    # task_id = 'написать функцию получающую id задания'
    # user_status = get_user_status()
    # deadline = datetime.strptime(get_dispatch_time(), "%H:%M") - datetime.timedelta()
    # check_deadline = datetime.nowget_deadline_time()
    # if user_status == 3 and check_deadline:


@router.message(F.reply_to_message.text.find('✅ Задание №') == 0)
async def answer_again(message: Message):
    await message.answer(
        text='Вы уже выполнили это задание, если вы хотите отредактировать свой ответ, тогда найдите его в ленте и '
             'нажмте "Редактировать" или ✏️'
    )

@router.message(F.reply_to_message.text.find('✏️✅ Задание №') == 0)
async def answer_edit_again(message: Message):
    await message.answer(
        text='Вы уже выполнили это задание, если вы хотите отредактировать свой ответ, тогда найдите его в ленте и '
             'нажмте "Редактировать" или ✏️'
    )


@router.callback_query(F.data == 'answer')
async def write_answer(callback: CallbackQuery, state: FSMContext):
    msg_id = callback.message.message_id
    task_text = callback.message.text
    task_text_html = callback.message.html_text
    entities = callback.message.entities
    task_id = entities[0].extract_from(task_text)

    await callback.message.answer(text='Напишите свой ответ.')

    await state.update_data(
        {'msg_id': msg_id, 'task_id': task_id, 'task_text': task_text, 'task_text_html': task_text_html})
    await state.set_state(SendTaskState.answer)
