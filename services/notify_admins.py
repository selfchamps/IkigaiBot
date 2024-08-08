"""Module for sending a message to the administrator"""
import logging

from aiogram import Bot, Router

from config import ADMINS
from loader import bot

router = Router()


async def on_startup_notify(bot: Bot):
    for admin in ADMINS:
        try:
            await bot.send_message(
                chat_id=admin,
                text="Бот запущен!",
                # reply_markup=get_like_kb(task_id=task_id)
                )
        except Exception as e:
            logging.exception(e)


@router.shutdown()
async def shutdown():
    for admin in ADMINS:
        await bot.send_message(chat_id=admin, text="Бот выключен!")
