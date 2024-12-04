import logging

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile
from aiogram.utils.markdown import hlink

from bot.dialogs import btn_text, msg
from config import START_DAY
from database.cache.storage import cache
from keyboards.inline_keyboards import next_btn, reg_btn
from keyboards.reply_keyboards import pay_btn, get_menu_kb
from loader import bot
from services.api_helpers import (get_description_step, get_day_data)
from services.cache_helpers import get_user_step, get_audio_path, get_description_step, get_user_status
# from keyboards.inline_keyboards import get_mian_kb
from services.cache_helpers import set_new_user_data
from services.misc.delta_weekday import get_delta_weekday
from services.misc.user_current_time import current_time

router = Router()


@router.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    """Handler command /start
    """
    chat_id = message.from_user.id  # считываем id юзера
    first_name = message.chat.first_name  # считываем имя пользователя
    user = cache.jget(key=chat_id)  # считываем данные пользователя из кэша

    if user is None:  # Проверяем есть ли данные юзера в кэше, если пользователь не обнаружен добавляем его в кэш
        try:
            set_new_user_data(chat_id=chat_id)  # Добавляет user_data в кэш
            logging.info(msg=msg.user_init)
        except Exception as _ex:
            logging.info(msg=f"INIT_USER_ERROR: {_ex}")

    user_step = get_user_step(chat_id=chat_id)
    text = get_description_step(step=user_step, lang="ru")
    audio_path = get_audio_path(step=user_step)

    # user_id = get_user_id(chat_id=chat_id)
    user_status = get_user_status(chat_id=chat_id)

    if user_status == 1:
        await message.answer(text=msg.payment_reminder,
                             reply_markup=pay_btn(btn_text.pay))

    elif user_status == 2:
        current_day = current_time(chat_id=chat_id, __format__='%w')
        delta_weekdays = get_delta_weekday(weekday=int(current_day), start_point=int(START_DAY))
        await message.answer(text=msg.days_before_start.format(delta_weekdays=delta_weekdays))

    elif user_status == 3:
        current_day = int(current_time(chat_id=chat_id, __format__='%w'))
        day_data = get_day_data(day_id=current_day)

        await message.answer(text=day_data['description']['ru'], reply_markup=get_menu_kb())
        # TODO добавить в бд информацию о днях и ссылку на изображение
        # await bot.send_photo(chat_id=chat_id, photo=' ', caption=day_data['planet']['ru'])

    else:
        print(user_status)
        await message.answer(
            text=text.format(name=first_name if first_name else msg.guest)
            if user_step == 1 else text.format(prompt=hlink(title='подсказка', url='https://telegra.ph/Xeon-09-26')),
            disable_web_page_preview=True,
            parse_mode="HTML",
            reply_markup=reg_btn(text=btn_text.registration) if user_step == 6 else next_btn(text=btn_text.next)
        )
        if audio_path is not None:
            logging.info(msg=audio_path)
            try:
                await bot.send_audio(chat_id=chat_id,
                                     audio=FSInputFile(path=audio_path, filename='Описание путешествия.mp3'))
            except Exception as _ex:
                logging.info(msg=f"ERROR: {_ex}")

        # if video_path is not None:
        #     try:
        #         await bot.send_video(chat_id=chat_id, audio=FSInputFile(path=video_path, filename='hello.mp4'))
        #     except Exception as e:
        #         logging.info(msg=f"ERORR: {e}")


# TODO разобраться как работает chat_join_requiest
@router.chat_join_request()
async def join_request_handler(message: Message):
    await message.answer("Куда ты ломишся олень")
    await bot.send_message(chat_id=929767548, text="Куда ты ломишся олень")
