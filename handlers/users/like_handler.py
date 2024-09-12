from aiogram import Router, F
from aiogram.types import CallbackQuery

from bot.dialogs import msg
from services.api_helpers import set_like_dislike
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

    # Инициализация или обновление словаря LIKES
    if task_id not in LIKES:
        LIKES[task_id] = []

    # Проверка того, отреагировал ли уже пользователь
    if chat_id in LIKES[task_id]:
        await callback.answer(text=msg.re_like)
    else:
        LIKES[task_id].append(chat_id)
        set_like_dislike(task_id=task_id, param=action)
        await callback.answer(text=msg.like if action == 'like' else msg.dislike)


@router.callback_query(MyCallback.filter(F.action.in_({'like', 'dislike'})))
async def reaction_handler(callback: CallbackQuery, callback_data: MyCallback):
    await __add_reaction(callback=callback, callback_data=callback_data)
