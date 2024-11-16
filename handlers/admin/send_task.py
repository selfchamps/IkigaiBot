from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
from arq import ArqRedis

from services.api_helpers import get_bot_data
from services.scheduler_task import send_task_message
from states.admin import FormStates

router = Router()
storage = MemoryStorage()


@router.message(Command("send_task"))
async def start_send_task(message: types.Message, state: FSMContext):
    await message.answer("Теперь введите chat_id пользователя:")
    await state.set_state(FormStates.chat_id)


@router.message(FormStates.chat_id)
async def process_chat_id(message: types.Message, state: FSMContext):
    try:
        chat_id = int(message.text)
        await state.update_data(chat_id=chat_id)
        await message.answer("Пожалуйста, введите номер задания:")
    except ValueError:
        await message.answer("Пожалуйста, введите корректный chat_id (число).")

    await state.set_state(FormStates.task_id)


@router.message(FormStates.task_id)
async def process_task_id(message: types.Message, state: FSMContext, arqredis: ArqRedis):
    try:
        user_data = await state.get_data()
        task_id = int(message.text)
        chat_id = user_data.get("chat_id")
        task_data = get_bot_data()['tasks'].get(str(task_id))

        if task_data:
            await send_task_message(redis=arqredis, chat_id=chat_id, task=str(task_id), task_data=task_data)
            await message.answer("Задание успешно отправлено!")
            await state.clear()  # Завершаем состояние
        else:
            await message.answer("Задание с таким ID не найдено.")
    except ValueError:
        await message.answer("Пожалуйста, введите корректный task_id (число).")
