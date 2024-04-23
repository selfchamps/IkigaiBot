"""My bot"""
import asyncio

from bot.set_bot_commands import set_default_commands
from config import BOT_DATA
from database.cache.storage import cache
from handlers.admin import (
    user_data_handler,
    list_user_handler,
    test
)
from handlers.users import (
    start_handler,
    next_handler,
    registration_handler,
    contact_handler,
    pay_handler,
    geo_handler,
    like_handler,
    answer_handler,
    answer_edit_handler,
    menu_handler,
    support_handler,
)
from loader import bot, dp
from services.api_service import api
from services.notify_admins import on_startup_notify
from services.scheduler_service import start_scheduler
from services.scheduler_task import start_timer


# dp = Dispatcher()
# bot = Bot(token=TOKEN, parse_mode=ParseMode.HTML)

async def start_bot() -> None:
    """
    Entry point
    """
    # Include router
    # dp.include_router(router=user_handler.router)
    dp.include_routers(
        start_handler.router,
        next_handler.router,
        registration_handler.router,
        geo_handler.router,
        contact_handler.router,
        pay_handler.router,
        like_handler.router,
        answer_handler.router,
        answer_edit_handler.router,
        user_data_handler.router,
        list_user_handler.router,
        menu_handler.router,
        support_handler.router,
        test.router
    )

    # Set bot data in cache
    cache.jset(key='bot', value=api.get(endpoint=BOT_DATA))

    # Set default menu commands
    commands_task = set_default_commands(bot=bot)

    # Start bot
    bot_task = dp.start_polling(bot)

    # Start scheduler
    scheduler_task = on_startup()

    # Send a message to admins about the launch of the bot
    notify_task = on_startup_notify(bot=bot)


    try:
        await asyncio.gather(commands_task, bot_task, scheduler_task, notify_task)
    except Exception as _ex:
        print(f"Error: {_ex}")
    finally:
        await bot.session.close()
    # Send a message to admins about the startup of the bot


if __name__ == '__main__':
    # TODO настроить логгирование
    # logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(start_bot())
