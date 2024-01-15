"""Module providing a function printing python version."""
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message, LabeledPrice, PreCheckoutQuery, ContentType, CallbackQuery
from keyboards.inline_keyboards import get_mian_kb
from main import bot


router = Router()


@router.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    """Handler command /start
    """
    chat_id = message.from_user.id  # считываем id юзера
    first_name = message.chat.first_name  # считываем имя пользователя
    reply_text = f'Привет, {first_name}! Твой чат-id: {chat_id}'

    await message.answer(
        text=reply_text,
        reply_markup=get_mian_kb()
    )


@router.callback_query(F.data == 'ok')
async def cancel_btn(callback: CallbackQuery):
    await callback.answer(text='Нажата кнопочка cancel', show_alert=True)


@router.callback_query(F.data == 'next')
async def next_btn(callback: CallbackQuery):
    """Handler next button
    """
    await callback.message.delete()


price = [
    LabeledPrice(label='Free', amount=1500 * 100),
    LabeledPrice(label='Group', amount=6000 * 100),
    LabeledPrice(label='Individual', amount=25000 * 100)
]


@router.message(F.text == 'Тарифы')
async def all_messages(message: Message):
    await message.answer_invoice(
        title='Free',
        description='Тариф условно бесплатный',
        provider_token='401643678:TEST:03ceeaf6-ee80-422a-89d0-a96f24b8054e',
        currency='rub',
        need_name=True,
        prices=[price[0]],
        start_parameter='example',
        payload='some_invoice'
    )
    await message.answer_invoice(
        title='Group',
        description='Тариф групповой',
        provider_token='401643678:TEST:03ceeaf6-ee80-422a-89d0-a96f24b8054e',
        currency='rub',
        need_name=True,
        prices=[price[1]],
        start_parameter='example',
        payload='some_invoice'
    )
    await message.answer_invoice(
        title='Individual',
        description='Тариф индивидуальный(с наставником)',
        provider_token='401643678:TEST:03ceeaf6-ee80-422a-89d0-a96f24b8054e',
        currency='rub',
        need_name=True,
        prices=[price[2]],
        start_parameter='example',
        payload='some_invoice'
    )


@router.pre_checkout_query()
async def pre_checkout_process(pre_checkout: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query_id=pre_checkout.id, ok=True)


# @router.message(F.content_type == ContentType.SUCCESSFUL_PAYMENT)
@router.message(F.successful_payment)
async def successful_pyment(message: Message):
    await message.answer(text='Оплата прошла успешна!')


# def register_user_handlers(dp: Dispatcher) -> None:
#     """Register user handler
#     """
#     dp.message.register(command_start_handler, F.text == '/start')
#     dp.message.register(all_messages, F.text)
#     # dp.pre_checkout_query(pre_checkout_process, F.query)
#     # dp.message.register(successful_pyment, F.types == ContentType.SUCCESSFUL_PAYMENT)
