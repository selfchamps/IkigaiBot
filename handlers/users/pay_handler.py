import types

from aiogram import F, Router
from aiogram.types import Message, PreCheckoutQuery, ContentType, LabeledPrice
from datetime import datetime, timedelta

from services.cache_helpers import get_user_status, get_user_tariff
from database.cache.storage import cache
from main import bot
from services.misc.delta_weekday import get_delta_weekday
from keyboards.reply_keyboards import get_main_menu_keyboard

router = Router()
price = [
    LabeledPrice(label='Free', amount=1500 * 100),
    LabeledPrice(label='Group', amount=6000 * 100),
    LabeledPrice(label='Individual', amount=25000 * 100)
]


@router.message(F.text == 'Перейти к оплате💵')
async def all_messages(message: Message):
    chat_id = message.from_user.id
    user_status = get_user_status(chat_id=chat_id)
    if user_status == 1:
        await message.answer_invoice(
            title='Free',
            description='Тариф условно бесплатный',
            provider_token='401643678:TEST:03ceeaf6-ee80-422a-89d0-a96f24b8054e',
            currency='rub',
            need_name=True,
            prices=[price[0]],
            start_parameter='example',
            payload='free_invoice'
        )
        await message.answer_invoice(
            title='Group',
            description='Тариф групповой',
            provider_token='401643678:TEST:03ceeaf6-ee80-422a-89d0-a96f24b8054e',
            currency='rub',
            need_name=True,
            prices=[price[1]],
            start_parameter='example',
            payload='group'
        )
        await message.answer_invoice(
            title='Individual',
            description='Тариф индивидуальный(с наставником)',
            provider_token='401643678:TEST:03ceeaf6-ee80-422a-89d0-a96f24b8054e',
            currency='rub',
            need_name=True,
            prices=[price[2]],
            start_parameter='example',
            payload='individual'
        )
    if user_status == 0 or user_status is None:
        await message.answer(text="Раздел 'Оплата' доступен только для зарегистрированных пользователей")

    if user_status > 1:
        await message.answer(text=f"Вы уже оплатили💵 тариф: <b>{get_user_tariff(chat_id=chat_id)}</b>",
                             reply_markup=get_main_menu_keyboard())

@router.pre_checkout_query()
async def pre_checkout_process(pre_checkout: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query_id=pre_checkout.id, ok=True)


# @router.message(F.content_type == ContentType.SUCCESSFUL_PAYMENT)
@router.message(F.successful_payment)
async def successful_pyment(message: Message):
    invoice = message.successful_payment.invoice_payload
    chat_id = message.chat.id
    user_data = cache.jget(key=chat_id)
    user_data.update({'status': 2, 'tariff': invoice})
    cache.jset(key=chat_id, value=user_data)
    weekday = datetime.now().weekday()  # доработать
    delta_weekdays = get_delta_weekday(weekday=weekday, start_point=5)

    if invoice == 'free':
        await message.answer(text=f'Поздравляем Вас! Теперь вы участник марафона. '
                                  f'Количество дней до начала: {delta_weekdays}',
                             reply_markup=get_main_menu_keyboard())
    elif invoice == 'group':
        await message.answer(text=f'Поздравляем Вас! Теперь вы участник марафона. '
                                  f'\nМарафон стартует каждую пятницу при условии набора группы из 5 человек.'
                                  f'\nЕсли группа не набирается, то старт переносится на следующую пятницу.'
                                  f'\n\nКоличество дней до начала: {delta_weekdays}',
                             reply_markup=get_main_menu_keyboard())
    else:
        await message.answer(text=f'Поздравляем Вас! Теперь вы участник марафона. '
                                  f'\nВаш личный наставник свяжется с вами в ближайшее время и назначит онлайн встречу.'
                                  f'Количество дней до начала: {delta_weekdays}',
                             reply_markup=get_main_menu_keyboard())
