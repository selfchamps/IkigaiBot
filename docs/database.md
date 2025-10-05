# Database and Cache

## database/cache/storage.py

### class Cache(redis.StrictRedis)
- jset(key, value)
- jget(key, default=None) -> Dict[str, int] | None
- jkeys() -> Dict[str, int] | None

Instance: `cache = Cache(host=REDIS_HOST, port=REDIS_PORT, password=REDIS_PASSWORD)`
