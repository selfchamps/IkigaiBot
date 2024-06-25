from aiogram import Bot

from config import TOKEN, POOL_SETTINGS


async def startup(ctx):
    ctx['bot'] = Bot(token=TOKEN)


async def shutdown(ctx):
    await ctx['bot'].session.close()


class WorkerSettings:
    redis_settings = POOL_SETTINGS
    on_startup = startup
    on_shutdown = shutdown
    functions = []
