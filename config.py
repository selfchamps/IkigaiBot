import logging
import os

from arq.connections import RedisSettings
from dotenv import load_dotenv

load_dotenv('.env')

# Log setting
logging.basicConfig(filename='bot/bot.log', filemode='w', datefmt="%Y-%m-%d %H:%M:%S",
                    format="[%(asctime)s.%(msecs)03d] %(module)15s:%(lineno)3d %(levelname)-7s %(message)s",
                    level=logging.INFO)
# logging.basicConfig(level=logging.INFO)

# Telegram
TOKEN = os.getenv("TOKEN")  # Bot token
PAY_TOKEN = os.getenv("PAY_TOKEN")  # Payment provider
BOT_NAME = os.getenv("BOT_NAME")  # Bot name
LANG = os.getenv("LANGUAGE")
ADMINS = os.getenv("ADMINS").split(" ")  # Admin list

# Api service
API_TOKEN = os.getenv("API_TOKEN")
API_URL = os.getenv("API_URL")
API_HEADERS = eval(os.getenv("API_HEADERS"))
API_PARAMS = eval(os.getenv("API_PARAMS"))
BOT_DATA = os.getenv("BOT_DATA")  # URL API(endpoint)
USER_DATA = os.getenv("USER_DATA")  # URL API(endpoint)

# Redis
REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = os.getenv("REDIS_PORT")
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")

# Server timezone
SERVER_TZ = int(os.getenv("SERVER_TZ"))

# Scheduler
T_STEP = os.getenv("T_STEP")  # Timer step(sec.)
DAYS = os.getenv("DAYS").split(" ")  # Days of the week for sending assignments
TIMES = os.getenv("SEND_TIMES")  # Time to send information about the day
START_DAY = os.getenv("START_DAY")  # Start trip

# Arq
POOL_SETTINGS = RedisSettings(host=REDIS_HOST, port=REDIS_PORT, database=1, password=REDIS_PASSWORD)

# User status
STATUS = {
    '0': 'inactive',  # незарегистрированный пользователь
    '1': 'registered',  # зарегался
    '2': 'paid',  # оплатил тариф
    '3': 'active',  # начал прохождение марафона(присваиваем по пятницам)
    '4': 'lost',  # проиграл, не выполнил задания
    '5': 'finish',  # прошел марафон до конца
    '6': 'frozen'  # замороженный(макс 3дня), далее статус active с того шага на котором остановился
}
