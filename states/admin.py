from aiogram.fsm.state import StatesGroup, State


class FormStates(StatesGroup):
    task_id = State()
    chat_id = State()
