from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards.inline_keyboards import redirect_account_btn, redirect_wheel_btn
from keyboards.reply_keyboards import get_info_kb, get_settings_kb, get_support_kb, get_main_menu_kb, cancel_btn, \
    buy_life_btn
from services.api_helpers import get_user_lives
from services.cache_helpers import get_user_data
from states.user_data_state import UserSupportState

router = Router()


@router.message(F.text == "Главное меню")
async def main_menu(message: Message):
    await message.answer(text='Добро пожаловать в "Главное меню" !', reply_markup=get_main_menu_kb())


@router.message(F.text == 'Жизни ❤️')
async def get_count_life(message: Message):
    chat_id = message.chat.id
    lives = int(get_user_lives(chat_id=chat_id))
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
        text='В профиле вы можете посмотреть личную информацию и результаты прохождения путешествия:',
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
        text='Выберите требуемый пункт меню.',
        reply_markup=get_main_menu_kb()
    )


@router.message(F.text == 'Логин и пароль 🔑')
async def get_login_and_pass(message: Message):
    chat_id = message.chat.id
    user_data = get_user_data(chat_id=chat_id)
    await message.answer(text=f"\nДанные для входа в личный кабинет:"
                              f"\nЛогин: {user_data['login']}"
                              f"\nПароль: {user_data['pass']}")


@router.message(F.text == 'Личный кабинет 🪪')
async def get_account(message: Message):
    chat_id = message.chat.id
    user_data = get_user_data(chat_id=chat_id)
    await message.answer(
        text=f"Для вохода в личный кабинет используйте:"
             f"\n🪪 <b>Логин</b>: {user_data['login']}"
             f"\n🔑 <b>Пароль</b>: {user_data['pass']}",
        reply_markup=redirect_account_btn()
    )


@router.message(F.text == 'Колесо баланса 🎡')
async def get_life_wheel(message: Message):
    chat_id = message.chat.id
    user_data = get_user_data(chat_id=chat_id)
    await message.answer(
        text=f"Для авторизации используйте:"
             f"\n🪪 <b>Логин</b>: {user_data['login']}"
             f"\n🔑 <b>Пароль</b>: {user_data['pass']}",
        reply_markup=redirect_wheel_btn()
    )


@router.message(F.text == 'Сообщить о проблеме 😱‍')
async def trouble(message: Message, state: FSMContext):
    await message.answer(
        text='Опишите проблемму с которой вы столкнулись и наши специалисты свяжутся с вами. 📲',
        reply_markup=cancel_btn())
    await state.set_state(UserSupportState.trouble)


@router.message(F.text == 'Поделиться идеей 💡')
async def idea(message: Message, state: FSMContext):
    await message.answer(
        text='Вы можете поделиться с нами своими идеями, замечаниями и предложениями.',
        reply_markup=cancel_btn())
    await state.set_state(UserSupportState.idea)


async def handler_cancel(message: Message, state: FSMContext, text: str, **kwargs) -> None:
    await message.answer(text=text, **kwargs)
    print('cancel')
    await state.clear()
