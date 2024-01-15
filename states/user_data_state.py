from aiogram.fsm.state import StatesGroup, State


class UserDataState(StatesGroup):
    input_number = State()