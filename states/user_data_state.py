from aiogram.fsm.state import StatesGroup, State


class UserDataState(StatesGroup):
    input_number = State()


# Состояние для обращения пользователя в техподдержку
class UserSupportState(StatesGroup):
    trouble = State()
    idea = State()
