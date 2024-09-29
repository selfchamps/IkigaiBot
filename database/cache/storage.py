import json
import logging
from typing import Dict

import redis

from config import REDIS_HOST, REDIS_PORT, REDIS_PASSWORD


class Cache(redis.StrictRedis):
    def __init__(self, host, port, password, charset="utf-8", decode_responses=True):
        super(Cache, self).__init__(
            host=host,
            port=port,
            password=password,
            charset=charset,
            decode_responses=decode_responses
        )
        logging.info("Redis start")

    def jset(self, key, value):  # В дальнейшем перейти на использование библиотек ujson или orjson
        """Convert python-object in JSON and save"""
        try:
            return self.set(key, json.dumps(value))
        except ConnectionError as _ex:
            logging.exception(f"Connection error: {_ex}")

    def jget(self, key, default=None) -> Dict[str, int] | None:
        """Return JSON and convert in python-object"""
        try:
            return json.loads(self.get(key)) if self.get(key) else None
        except KeyError as _ex:
            logging.exception(f"Get KeyError: {_ex}")
            return default

# TODO временный метод
    def jkeys(self) -> Dict[str, int] | None:
        try:
            return self.keys(pattern='*') if self.keys(pattern='*') else None
        except KeyError as _ex:
            logging.exception(f"Get KeyError: {_ex}")


cache = Cache(host=REDIS_HOST,
              port=REDIS_PORT,
              password=REDIS_PASSWORD)
