import logging

from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from arq import ArqRedis

from bot.dialogs import msg
from loader import bot
from services.api_helpers import get_task_by_id
from services.misc.my_callback_data import TaskCallback, MyCallback
from states.user import EditAnswerState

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


@router.callback_query(TaskCallback.filter(F.action == "view"))
async def view(callback: CallbackQuery, callback_data: TaskCallback):
    task_id = callback_data.data
    task_text = get_task_by_id(task_id=task_id)
    task_text = f"Задание №{task_id}\n{task_text}"

    builder = InlineKeyboardBuilder()
    builder.add(
        InlineKeyboardButton(
            text="Свернуть",
            callback_data=TaskCallback(action="collapse", data=task_id).pack(),
        )
    )

    await callback.message.edit_text(text=task_text, reply_markup=builder.as_markup())


@router.callback_query(TaskCallback.filter(F.action == "collapse"))
async def collapse(callback: CallbackQuery, callback_data: TaskCallback):
    task_id = callback_data.data
    task_text = get_task_by_id(task_id=task_id)[:30]

    builder = InlineKeyboardBuilder()
    builder.add(
        InlineKeyboardButton(
            text=f"Полный текст",
            callback_data=TaskCallback(action="view", data=task_id).pack(),
        ),
    )

    await callback.message.edit_text(text=task_text, reply_markup=builder.as_markup())


@router.callback_query(MyCallback.filter(F.action == "edit"))
async def edit(callback: CallbackQuery, state: FSMContext, callback_data: MyCallback):
    number = callback_data.data
    number1 = callback.message.message_id

    # Отправляем сообщение и получаем его id
    msg_send = await callback.message.answer(
        text=f"Напишите свой ответ, на задание №{number}"
    )
    msg_id = msg_send.message_id

    # Записываем данные в состояние
    await state.update_data({"msg_id": number1, "msg2": msg_id, "num": number})
    # Устанавливаем состояние "редиктирование ответа"
    await state.set_state(EditAnswerState.edited_answer)


@router.message(EditAnswerState.edited_answer)
async def change(message: Message, state: FSMContext, arqredis: ArqRedis):
    # получаем данные из стейта
    chat_id = message.from_user.id
    data = await state.get_data()
    text = message.text

    # Добавляем в очередь задачу на запись ответа пользователя в БД
    await arqredis.enqueue_job(
        function="user_answer",
        chat_id=chat_id,
        task_id=data["num"],
        text_answer=text
    )

    await bot.edit_message_text(
        text=f'Ответ №{data["num"]}: {text}', chat_id=chat_id, message_id=data["msg_id"]
    )
    await bot.edit_message_text(
        text=f'Ответ на задание №{data["num"]} изменен!\nПрокрутив ленту до задания №{data["num"]} вы можете увидеть результат.',
        chat_id=chat_id,
        message_id=data["msg2"],
    )
    await message.delete()
    # Операция завершена очищаем стейт
    await state.clear()
