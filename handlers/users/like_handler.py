from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.cache_helpers import set_like_dislike
from services.misc.my_callback_data import MyCallback

LIKES = {}

router = Router()


async def __add_reaction(callback: CallbackQuery, callback_data: MyCallback) -> None:
    """
    Вызывает функцию добавления реакции (like, dislike), проверяет оставлял ли пользователь реакцию ранее,
    отправляет сообщение пользователю.
    @param callback: CallbackQuery
    @param callback_data: MyCallback
    @return: None
    """
    chat_id: str | int = callback.from_user.id
    action: str = callback_data.action
    task_id: str | int = callback_data.data

    if LIKES.get(task_id) and chat_id in LIKES[task_id]:
        await callback.answer(text='Спасибо, Вы уже делились с нами вашим мнением.')
    else:
        LIKES.update({task_id: [chat_id]})
        set_like_dislike(task_id=task_id, param=action)
        await callback.answer(text='Спасибо! Ваше мнене очень важно.')


@router.callback_query(MyCallback.filter(F.action == 'like'))
async def like_handler(callback: CallbackQuery, callback_data: MyCallback):
    await __add_reaction(callback=callback, callback_data=callback_data)


@router.callback_query(MyCallback.filter(F.action == 'dislike'))
async def like_handler(callback: CallbackQuery, callback_data: MyCallback):
    await __add_reaction(callback=callback, callback_data=callback_data)
