import asyncio
import datetime as dt

from scheduler.asyncio import Scheduler

from services import scheduler_task
from services.scheduler_task import start_trip


async def start_scheduler() -> None:
    # loop = asyncio.get_running_loop()
    # schedule = Scheduler(loop=loop)
    schedule = Scheduler()
    schedule.daily(dt.time(hour=8, minute=20, second=0), start_trip)
    schedule.cyclic(dt.timedelta(minutes=1), scheduler_task.send_task)
    schedule.cyclic(dt.timedelta(hours=1), scheduler_task.next_day)

    while True:
        await asyncio.sleep(1)
