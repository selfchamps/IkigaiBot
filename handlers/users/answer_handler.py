import json
import logging
from datetime import timedelta

from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from arq import ArqRedis

from bot.dialogs import msg, btn_text
from config import ADMINS
from database.cache.storage import cache
from handlers.users.menu_handler import handler_cancel
from keyboards.reply_keyboards import cancel_btn_with_icon, get_menu_kb
from loader import bot
from services.api_helpers import get_bot_data
from services.api_helpers import get_user_id, get_user_data
from services.cache_helpers import get_user_tariff
from services.misc.my_callback_data import MyCallback, TaskCallback
from states.user import AnswerState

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
        await message.answer(text=msg.answer.format(task_id=task_id))

        user_id = get_user_id(chat_id=chat_id)
        user_data = get_user_data(user_id=user_id)
        user_data['answers'].update({task_id: text_msg})
        await message.answer(text=json.dumps(user_data, ensure_ascii=False, indent=4))
        cache.jset(key=chat_id, value=user_data)

        # смена статуса (отмечает галочкой сообщения на которые был получен ответ)
        await message.reply_to_message.edit_text(f"\U00002705 {task_text_html}")
    except TypeError as _ex:
        await message.answer(text=msg.error)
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
        text=msg.task_compete
    )


@router.message(F.reply_to_message.text.find('✏️✅ Задание №') == 0)
async def answer_edit_again(message: Message):
    await message.answer(
        text=msg.task_compete
    )


@router.callback_query(F.data == 'answer')
async def write_answer(callback: CallbackQuery, state: FSMContext):
    """Метод-обработчик кнопки 'Ответ'"""
    if callback.message.text:
        msg_type = "text"
        task_text = callback.message.text
        entities = callback.message.entities
    else:
        msg_type = "photo"
        task_text = callback.message.caption
        entities = callback.message.caption_entities

    msg_id = callback.message.message_id
    task_text_html = callback.message.html_text
    task_id = entities[0].extract_from(task_text)

    await callback.message.answer(text=msg.write_answer, reply_markup=cancel_btn_with_icon())

    await state.update_data(
        {'msg_id': msg_id, 'task_id': task_id, 'task_text': task_text, 'task_text_html': task_text_html,
         'msg_type': msg_type})
    await state.set_state(AnswerState.answer)


@router.message(F.voice)
async def audio_msg(message: Message):
    """Обработчик голосовых ответов"""
    chat_id = message.chat.id
    file_id = message.voice.file_id
    file = await bot.get_file(file_id=file_id)
    file_path = file.file_path
    try:
        await bot.download_file(file_path=file_path, destination=f"audio/{chat_id}.mp3")
        await bot.send_message(chat_id=chat_id, text=msg.answer_simple)
    except Exception as _ex:
        await bot.send_message(chat_id=chat_id,
                               text=msg.error_send_admin)
        await bot.send_message(chat_id=ADMINS[0], text=msg.error_audio.format(_ex=_ex))

    # await message.reply_voice(voice=file_id, caption='MyFile')


@router.message(AnswerState.answer)
async def ok(message: Message, state: FSMContext, arqredis: ArqRedis) -> None:
    """Обработчик ответов пользователя"""
    text_answer = message.text

    if text_answer == 'Отмена ❎':
        await handler_cancel(message=message, state=state, text="Действие отменено.", reply_markup=get_menu_kb())
        return

    chat_id = message.chat.id
    data = await state.get_data()
    msg_type = data['msg_type']
    task_text = data['task_text']
    task_text_html = data['task_text_html']
    task_text_id = data['msg_id']
    tariff = get_user_tariff(chat_id=chat_id)

    # TODO вынести блок try except в отдельную функцию
    try:
        logging.info(msg=task_text)
        task_id = data['task_id']

        # Добавляем ответ пользователя в кэш и отправляем его Админу
        # user_id = get_user_id(chat_id=chat_id)
        # user_data = get_usr_data(user_id=user_id)
        # user_data['data']['answers'].update({task_id: text_answer})
        # api.patch(endpoint=f'user_data/{user_id}', data=user_data)
        # await bot.send_message(chat_id=ADMINS[0], text=user_id)user_id
        # await bot.send_message(chat_id=ADMINS[0], text=json.dumps(user_data, ensure_ascii=False, indent=4))

        # Добавляем в очередь задачу на запись ответа пользователя в БД
        await arqredis.enqueue_job(
            function="user_answer",
            _defer_by=timedelta(seconds=1),
            chat_id=chat_id,
            task_id=task_id,
            text_answer=text_answer
        )

        # Сообщение пользователю о полученном ответе
        await message.answer(text=msg.answer.format(task_id=task_id), reply_markup=get_menu_kb())

        # смена статуса (отмечает галочкой сообщения на которые был получен ответ)
        if msg_type == "photo":
            await bot.edit_message_caption(chat_id=chat_id, message_id=str(task_text_id), caption=f"✅ {task_text_html}")
        else:
            await bot.edit_message_text(chat_id=chat_id, text=f"\U00002705 {task_text_html}",
                                        message_id=str(task_text_id))
    except TypeError as _ex:
        # Сообщение пользователю в случае ошибки
        await message.answer(text=msg.error_send_admin)

        # Сообщение администратору в случае ошибки
        await bot.send_message(chat_id=ADMINS[0], text=f"ANSWER_ERROR: {chat_id} - {_ex}")
        logging.exception(f"ANSWER_ERROR: {chat_id} - {_ex}")

    # TODO доработать дублирование сообщений в группу
    if tariff == 'group':
        try:
            # chat_id - id группы в которую будут дублироваться ответы пользователей
            bot.send_message(chat_id="", text=text_answer)
        except Exception as _ex:
            logging.exception(f"REDIRECT_ANSWER_ERROR: {chat_id} - {_ex}")

    await state.clear()


@router.message(F.text == 'Мои ответы 💬')
async def my_answers(message: Message):
    tasks = get_bot_data()['tasks']
    chat_id = message.from_user.id
    user_id = get_user_id(chat_id=chat_id)
    user_answers = get_user_data(user_id=user_id)['data']['answers']

    if user_answers == {}:
        await message.answer(text=msg.no_answer)
    else:
        for key, value in user_answers.items():
            task = tasks[f'{key}']['text']['ru'][:35]

            # for i in range(1, 6):
            #     # Текст задания по номеру
            #     task_text = get_task_by_id(task_id=str(i))

            builder = InlineKeyboardBuilder()
            builder.add(

                InlineKeyboardButton(text=btn_text.edit,
                                     callback_data=MyCallback(action='edit', data=str(key)).pack()),
            )

            builder2 = InlineKeyboardBuilder()
            builder2.add(
                InlineKeyboardButton(text=btn_text.full_text,
                                     callback_data=TaskCallback(action='view', data=str(key)).pack()),
            )

            await message.answer(text=f"Задание №{key}\n {task}...", reply_markup=builder2.as_markup(),
                                 disable_notification=True)
            await message.answer(text=f'{value}. Задание ! №{key}', reply_markup=builder.as_markup(),
                                 disable_notification=True)
