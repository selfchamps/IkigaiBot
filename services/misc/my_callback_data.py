from aiogram.filters.callback_data import CallbackData


class MyCallback(CallbackData, prefix='my'):
    action: str
    data: str


class AnswerCallback(CallbackData, prefix='answer'):
    action: str
    data: str


class TaskCallback(CallbackData, prefix='task'):
    action: str
    data: str


class TestCallback(CallbackData, prefix='test'):
    action: str
    data: str
