import logging

from aiogram import Router, F
from aiogram.types import Message

from bot.dialogs import msg

router = Router()


@router.edited_message(F.reply_to_message.text.startswith("✅ Задание №"))
async def answer_edit_handler(message: Message, arqredis: ArqRedis):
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
        await message.answer(text=msg.edit_answer.format(task_id=task_id))

        # Добавляем в очередь задачу на запись ответа пользователя в БД
        await arqredis.enqueue_job(
            function="user_answer",
            chat_id=chat_id,
            task_id=task_id,
            text_answer=text_msg,
        )

        # смена статуса (отмечает галочкой сообщения на которые был получен ответ)
        await message.reply_to_message.edit_text(text=f"✏️{task_text_html}")

    except TypeError as _ex:
        await message.answer(text=msg.error)
        logging.exception(_ex)


@router.edited_message(F.reply_to_message.text.startswith("✏️✅ Задание №"))
async def answer_re_edit_handler(message: Message, arqredis: ArqRedis):
    entities = message.reply_to_message.entities
    task_text = message.reply_to_message.text
    chat_id = message.chat.id
    text_msg = message.text

    try:
        task_id = entities[0].extract_from(task_text)
        logging.info(msg=text_msg)
        await message.answer(text=msg.re_edit_anser.format(task_id=task_id))

        # Добавляем в очередь задачу на запись ответа пользователя в БД
        await arqredis.enqueue_job(
            function="user_answer",
            chat_id=chat_id,
            task_id=task_id,
            text_answer=text_msg,
        )

    except TypeError as _ex:
        await message.answer(text=msg.error)
        logging.exception(_ex)
