from datetime import datetime

from aiogram import F, Router
from aiogram.types import Message, PreCheckoutQuery, LabeledPrice

from config import PAY_TOKEN
from database.cache.storage import cache
from keyboards.reply_keyboards import get_menu_kb
from main import bot
from services.cache_helpers import get_user_status, get_user_tariff
from services.misc.delta_weekday import get_delta_weekday

router = Router()
price = [
    LabeledPrice(label='ALONE', amount=990 * 100),
    LabeledPrice(label='GROUP', amount=3000 * 100),
    LabeledPrice(label='INDIVIDUAL', amount=15000 * 100)
]


@router.message(F.text == 'Перейти к оплате💵')
async def all_messages(message: Message):
    chat_id = message.from_user.id
    user_status = get_user_status(chat_id=chat_id)
    if user_status == 1:
        await message.answer_invoice(
            title='ALONE',
            description='Тариф «Один» (без встреч с проводником)',
            provider_token=PAY_TOKEN,
            currency='rub',
            need_name=True,
            prices=[price[0]],
            start_parameter='example',
            payload='alone'
        )
        await message.answer_invoice(
            title='GROUP',
            description='Тариф «Групповой» (2 встречи с проводником)',
            provider_token=PAY_TOKEN,
            currency='rub',
            need_name=True,
            prices=[price[1]],
            start_parameter='example',
            payload='group'
        )
        await message.answer_invoice(
            title='INDIVIDUAL',
            description='Тариф «Индивидуальный» (на всем пути с проводником)',
            payload='individual',
            provider_token=PAY_TOKEN,
            currency='rub',
            need_name=True,
            prices=[price[2]],
            start_parameter='example',
        )

    if user_status == 0 or user_status is None:
        await message.answer(text="Раздел «Оплата» доступен только для зарегистрированных пользователей")

    if user_status > 1:
        await message.answer(text=f"Вы уже оплатили💵 тариф: <b>{get_user_tariff(chat_id=chat_id)}</b>",
                             reply_markup=get_menu_kb())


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
    delta_weekdays = get_delta_weekday(weekday=weekday, start_point=4)

    if invoice == 'alone':
        await message.answer(text=f'Поздравляем Тебя! Теперь ты участник путешествия. '
                                  f'Количество дней до начала: {delta_weekdays}',
                             reply_markup=get_menu_kb())
    elif invoice == 'group':
        await message.answer(text=f'Поздравляем Тебя! Теперь ты участник путешествия. '
                                  f'\nМарафон стартует каждую пятницу при условии набора группы из 5 человек.'
                                  f'\nЕсли группа не набирается, то старт переносится на следующую пятницу.'
                                  f'\n\nКоличество дней до начала: {delta_weekdays}',
                             reply_markup=get_menu_kb())
    else:
        await message.answer(text=f'Поздравляем Тебя! Теперь ты участник путешествия. '
                                  f'\nТвой личный наставник свяжется с тобой в ближайшее время и назначит онлайн встречу.'
                                  f'Количество дней до начала: {delta_weekdays}',
                             reply_markup=get_menu_kb())
