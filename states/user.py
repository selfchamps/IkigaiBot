from aiogram.fsm.state import StatesGroup, State


class UserState(StatesGroup):
    state = State()


class EditAnswerState(StatesGroup):
    edited_answer = State()


class AnswerState(StatesGroup):
    answer = State()
