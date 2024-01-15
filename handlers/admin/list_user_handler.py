from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from database.cache.storage import cache


router = Router()


@router.message(Command("usr_list"))
async def get_list_users_cache(message: Message):
    list_keys = cache.jkeys()
    list_chat_id = [item for item in list_keys if item != 'bot']
    text = '\n'.join(list_chat_id)
    await message.answer(text=text)