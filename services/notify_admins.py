"""Module for sending a message to the administrator"""
import logging

from aiogram import Bot

from config import ADMINS
from keyboards.inline_keyboards import get_like_kb


async def on_startup_notify(bot: Bot):
    for admin in ADMINS:
        try:
            task_id = '777'
            await bot.send_message(
                chat_id=admin,
                text="Бот запущен!",
                # reply_markup=get_like_kb(task_id=task_id)
                )
        except Exception as e:
            logging.exception(e)
