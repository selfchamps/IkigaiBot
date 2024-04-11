import logging
from datetime import datetime

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile
from aiogram.utils.markdown import hlink

from database.cache.storage import cache
from keyboards.inline_keyboards import next_btn, reg_btn
from keyboards.reply_keyboards import pay_btn
from loader import bot
# from keyboards.inline_keyboards import get_mian_kb
from services.cache_helpers import (get_description_step, get_user_step, set_new_user_data,
                                    get_day_data_by_chat_id, get_user_status, get_audio_path)
from services.misc.delta_weekday import get_delta_weekday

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
            logging.info(msg="Новый пользователь инициирован")
        except Exception as _ex:
            logging.info(msg=f"INIT_USER_ERROR: {_ex}")

    user_step = get_user_step(chat_id=chat_id)
    text = get_description_step(step=user_step, lang="ru")
    audio_path = get_audio_path(step=user_step)

    user_status = get_user_status(chat_id=chat_id)

    if user_status == 1:
        await message.answer(text='Герой, не забудь оплатить путешествие, для этого тебе нужно нажать кнопку'
                                  ' "Перейти к оплате💵", выбрать тариф и оплатить его.',
                             reply_markup=pay_btn('Перейти к оплате💵'))

    elif user_status == 2:
        weekday = datetime.now().weekday()  # доработать
        delta_weekdays = get_delta_weekday(weekday=weekday, start_point=4)
        await message.answer(text=f'Количество дней до начала путешествия: {delta_weekdays}')

    elif user_status == 3:
        day_data = get_day_data_by_chat_id(chat_id=chat_id)
        print(day_data)

        await message.answer(text=day_data['name']['ru'])
        # TODO добавить в бд информацию о днях и ссылку на изображение
        # await bot.send_photo(chat_id=chat_id, photo=' ', caption=day_data['planet']['ru'])

    else:
        print(user_status)
        await message.answer(
            text=text.format(name=first_name if first_name else 'Гость')
            if user_step == 1 else text.format(prompt=hlink(title='подсказка', url='https://telegra.ph/Xeon-09-26')),
            disable_web_page_preview=True,
            parse_mode="HTML",
            reply_markup=reg_btn(btn_text="Регистрация") if user_step == 6 else next_btn(btn_text="Далее ⏩️")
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
