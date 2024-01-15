from aiogram import Router, F
from aiogram.types import CallbackQuery

router = Router()


@router.message(F.data == 'yes')
async def answer_yes(callback: CallbackQuery):
    await callback.message.delete_reply_markup()


@router.message(F.data == 'no')
async def answer_no(callback: CallbackQuery):
    await callback.message.delete_reply_markup()
