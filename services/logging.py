import logging
import sys

# writing logs to a file
logging.basicConfig(level=logging.INFO, stream=sys.stdout, filename="bot/bot.log", filemode="w")

# output logs to terminal
# logging.basicConfig(level=logging.INFO, stream=sys.stdout)