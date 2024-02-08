import logging
import os
from dotenv import load_dotenv


load_dotenv('.env')
logging.basicConfig(level=logging.INFO)

# Bot name
BOT_NAME = 'SunRiser'

# Admin list
ADMINS = os.getenv("ADMINS").split(" ")

# Telegram
TOKEN = os.getenv("TOKEN")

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

# Scheduler
# DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
# TIMES = ["06:25", "16:23", "05:25", "07:20"]
TIMES = ["07:00", "08:00", "21:00", "23:40"]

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
