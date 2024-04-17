from aiogram import Router, F
from aiogram.types import Message

from keyboards.reply_keyboards import get_info_kb, get_settings_kb, get_support_kb, get_main_menu_keyboard
from services.cache_helpers import get_user_lives

router = Router()


@router.message(F.text == "Главное меню")
async def main_menu(message: Message):
    await message.answer(text='Добро пожаловать в "Главное меню" !', reply_markup=get_main_menu_kb())


@router.message(F.text == 'Жизни ❤️')
async def get_count_life(message: Message):
    chat_id = message.chat.id
    lives = get_user_lives(chat_id=chat_id)
    hearts = ''
    for item in range(1, 4):
        if item <= lives:
            hearts += '❤️'
        else:
            hearts += '🩶'

    await message.answer(text=f'Количество ваших жизней: {lives}')
    await message.answer(text=f'{hearts}', reply_markup=buy_life_btn())


@router.message(F.text == 'Профиль 👤')
async def get_menu_info(message: Message):
    await message.answer(
        text='В профиле вы можете посмотреть личную информацию и результаты прохождения марафона:',
        reply_markup=get_info_kb()
    )


@router.message(F.text == 'Настройки ⚙️')
async def get_menu_settings(message: Message):
    await message.answer(
        text='В этом меню вы можете настроить свой часовой пояс, пароль от личного кабинета и д.р.:',
        reply_markup=get_settings_kb()
    )


@router.message(F.text == 'Поддержка ⁉️')
async def get_menu_support(message: Message):
    await message.answer(
        text='В разделе меню "Поддержка" вы можете можете сообщить о возникшей проблеме(в свободной форме) или поделится с нами интересной идеей или предложением',
        reply_markup=get_support_kb()
    )


@router.message(F.text == 'В главное меню ⬅️')
async def get_main_menu(message: Message):
    await message.answer(
        text='Выберите требуемый пунк меню.',
        reply_markup=get_main_menu_keyboard()
        reply_markup=get_main_menu_kb()
    )

    )
