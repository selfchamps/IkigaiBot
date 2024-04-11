import logging
import os

from dotenv import load_dotenv

load_dotenv('.env')
# logging.basicConfig(level=logging.INFO)
logging.basicConfig(filename='bot/bot.log', filemode='w', level=logging.INFO)

# Bot name
BOT_NAME = 'SunRiser'

# Admin list
ADMINS = os.getenv("ADMINS").split(" ")

# Telegram
TOKEN = os.getenv("TOKEN")

# Payment provider
PAY_TOKEN = os.getenv("PAY_TOKEN")

# Api service
API_TOKEN = os.getenv("API_TOKEN")
API_URL = os.getenv("API_URL")
API_HEADERS = eval(os.getenv("API_HEADERS"))
API_PARAMS = eval(os.getenv("API_PARAMS"))

# Redis
REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = os.getenv("REDIS_PORT")
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")

# URL API
BOT_DATA = 'bot_data/SunRiser'
USER_DATA = 'user_data'

# Language ru/en
LANG = 'ru'

# Timer step(sec.)
T_STEP = 5

# Scheduler
# Days of the week for sending assignments
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

# Time to send informatiin about the day
TIMES = os.getenv("SEND_TIMES")

# Server timezone
SERVER_TZ = int(os.getenv("SERVER_TZ"))

# Start marathon
# START_DAY = int(os.getenv("START_DAY"))
START_DAY = os.getenv("START_DAY")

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
