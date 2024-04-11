import json
import logging

from aiogram import Router, F
from aiogram.types import Message

from database.cache.storage import cache
from services.cache_helpers import get_user_data

router = Router()


# @router.edited_message()
# async def answer_edit_handler(message: Message):
#     # await message.reply_to_message.edit_text(text=message.text)
#     await message.answer("Ответ на задание успешно отредактирован")


@router.edited_message(F.reply_to_message.text.startswith('✅ Задание №'))
async def answer_edit_handler(message: Message):
    entities = message.reply_to_message.entities
    task_text = message.reply_to_message.text
    task_text_html = message.reply_to_message.html_text
    chat_id = message.chat.id
    text_msg = message.text

    # TODO после тестов удалить
    logging.info(msg=[entities, task_text, chat_id, text_msg])

    try:
        task_id = entities[0].extract_from(task_text)
        logging.info(msg=text_msg)
        await message.answer(text=f"Ответ на задание номре: {task_id}, успешно изменен!💫")

        # Тестовые данные
        user_data = get_user_data(chat_id=chat_id)
        user_data['answers'].update({task_id: text_msg})
        await message.answer(text=json.dumps(user_data, ensure_ascii=False, indent=4))
        cache.jset(key=chat_id, value=user_data)

        # смена статуса (отмечает галочкой сообщения на которые был получен ответ)
        await message.reply_to_message.edit_text(text=f"✏️{task_text_html}")

    except TypeError as _ex:
        await message.answer(text="Что-то пошло не так, обратитесь к администратору!")
        logging.exception(_ex)


@router.edited_message(F.reply_to_message.text.startswith('✏️✅ Задание №'))
async def answer_edited_handler(message: Message):
    entities = message.reply_to_message.entities
    task_text = message.reply_to_message.text
    chat_id = message.chat.id
    text_msg = message.text

    try:
        task_id = entities[0].extract_from(task_text)
        logging.info(msg=text_msg)
        await message.answer(text=f"Ответ на задание номре: {task_id}, повторно изменен!💫")

        # Тестовые данные
        user_data = get_user_data(chat_id=chat_id)
        user_data['answers'].update({task_id: text_msg})
        await message.answer(text=json.dumps(user_data, ensure_ascii=False, indent=4))
        cache.jset(key=chat_id, value=user_data)

    except TypeError as _ex:
        await message.answer(text="Что-то пошло не так, обратитесь к администратору!")
        logging.exception(_ex)
