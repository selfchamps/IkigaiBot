from aiogram import F, Router
from aiogram.types import Message

import services.cache_helpers
from config import ADMINS
from database.cache.storage import cache
from keyboards.reply_keyboards import pay_btn
from loader import bot
from services.api_service import api
from services.misc.pass_generator import get_pass

router = Router()


@router.message(F.contact)
# async def contact_handler(message: Message):
#     chat_id = message.chat.id
#     password = get_pass()
#     username = f"user_{message.from_user.id}"
#     response = api.post('users', {
#         "username": username,
#         "password": password,
#         "email": "",
#         "date_of_birth": "2023-10-19",
#         "bot_id": 2,
#         "user_data": {"step": 4, "day": 1, "lives": 3, "freezing": 3, "tariff": None, "status": 1, "answer": {}}
#     })
#     if response:
#         user_data = api.get('user_data', {'user_id': response["id"]})['results'][0]['data']
#         cache.jset(key=chat_id, value=user_data)
#         await message.answer(text=f'{user_data}')
#
#     await message.answer(text=response.__str__())  # удалить после тестирования
#     await message.answer(text=f'Поздравляю, вы зарегистрированы!👏 '
#                               f'\n🪪<i>ЛОГИН:</i> <b>{username}</b>,'
#                               f'\n🔑<i>ПАРОЛЬ</i>: <b>{password}</b>'
#                               f'\nдля входа на площадку selfchamps.com.',
#                          reply_markup=pay_btn('Перейти к оплате💵'))
#     await message.delete()


async def contact_handler(message: Message):
    chat_id = message.chat.id
    message_id = message.message_id
    phone = message.contact.phone_number
    password = get_pass()
    username = f"user_{message.from_user.id}"

    print(phone)

    # Обновляем статус пользователя
    user_data = services.cache_helpers.get_user_data(chat_id=chat_id)
    user_data.update({'status': 1})

    response = api.post('users', {
        "username": username,
        "password": password,
        "email": "",
        "date_of_birth": "2023-10-19",
        "phone": phone,
        "chat_id": chat_id,
        "bot_id": 2, # Default value for this bot
        "user_data": user_data
    })
    if response:
        user_data = api.get('user_data', {'user_id': response["id"]})['results'][0]['data']
        user_data.update({'login': username, 'pass': password})  # Добовляет в кэш логин и пароль
        cache.jset(key=chat_id, value=user_data)
        await bot.send_message(chat_id=ADMINS[0], text=f'{user_data}')

    await bot.send_message(chat_id=ADMINS[0],
                           text=response.__str__())  # удалить после тестирования(сообщеник для разработчика)
    await message.answer(text=f'Поздравляю, ты зарегестрировался! 🎉'
                              f'\n'
                              f'\n🪪<i> ЛОГИН:</i> <b>{username}</b>'
                              f'\n🔑<i> ПАРОЛЬ</i>: <b>{password}</b>'
                              f'\n'
                              f'\nP.S. Для входа в личный кабинет платформы selfchamps.com '
                              f'используй выше указанные данные.\n\nЖми «ПЕРЕЙТИ К ОПЛАТЕ 💵»',
                         reply_markup=pay_btn('Перейти к оплате💵'))

    # Удаляем предпоследнее и последнее сообщение
    await bot.delete_message(chat_id=chat_id, message_id=message_id - 1)
    await message.delete()
