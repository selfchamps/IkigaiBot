from datetime import datetime

from aiogram import F, Router
from aiogram.types import Message, PreCheckoutQuery, LabeledPrice

from bot.dialogs import msg
from config import PAY_TOKEN
from database.cache.storage import cache
from keyboards.reply_keyboards import get_menu_kb
from main import bot
from services.api_helpers import get_user_id
from services.api_helpers import get_user_status
from services.cache_helpers import get_user_tariff
from services.misc.delta_weekday import get_delta_weekday

router = Router()
price = [
    LabeledPrice(label=msg.tariff[0], amount=990 * 100),
    LabeledPrice(label=msg.tariff[1], amount=3000 * 100),
    LabeledPrice(label=msg.tariff[2], amount=15000 * 100)
]


@router.message(F.text == 'ПЕРЕЙТИ К ОПЛАТЕ💵')
async def all_messages(message: Message):
    chat_id = message.from_user.id
    user_id = get_user_id(chat_id=chat_id)
    user_status = get_user_status(user_id=user_id)
    if user_status == 1:
        await message.answer_invoice(
            title=msg.tariff[0],
            description=msg.tariff_description[0],
            provider_token=PAY_TOKEN,
            currency='rub',
            need_name=True,
            prices=[price[0]],
            start_parameter='example',
            payload='alone'
        )
        await message.answer_invoice(
            title=msg.tariff[1],
            description=msg.tariff_description[1],
            provider_token=PAY_TOKEN,
            currency='rub',
            need_name=True,
            prices=[price[1]],
            start_parameter='example',
            payload='group'
        )
        await message.answer_invoice(
            title=msg.tariff[2],
            description=msg.tariff_description[2],
            payload='individual',
            provider_token=PAY_TOKEN,
            currency='rub',
            need_name=True,
            prices=[price[2]],
            start_parameter='example',
        )

    if user_status == 0 or user_status is None:
        await message.answer(text=msg.access_denied)

    if user_status > 1:
        await message.answer(text=msg.already_paid.format(user_tariff=get_user_tariff(chat_id=chat_id)),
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
        await message.answer(text=msg.start_alone + ' ' + msg.days_before_start.format(delta_weekdays=delta_weekdays),
                             reply_markup=get_menu_kb())
    elif invoice == 'group':
        await message.answer(text=msg.start_group.format(delta_weekdays=delta_weekdays),
                             reply_markup=get_menu_kb())
    else:
        await message.answer(text=msg.start_individual.format(delta_weekdays=delta_weekdays),
                             reply_markup=get_menu_kb())
