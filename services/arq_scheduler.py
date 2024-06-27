from aiogram import Bot
from arq import cron

from config import TOKEN, POOL_SETTINGS
from services.api_helpers import get_user_id, get_usr_data
from services.api_service import api
from services.scheduler_task import send_msg
from services.scheduler_task import send_task


async def startup(ctx):
    ctx['bot'] = Bot(token=TOKEN)


async def shutdown(ctx):
    await ctx['bot'].session.close()


class WorkerSettings:
    redis_settings = POOL_SETTINGS
    on_startup = startup
    on_shutdown = shutdown
    functions = [send_msg, send_task]
    cron_jobs = [
        cron(send_task, minute=0),
    ]
