import os
import redis

redis_conn = redis.Redis.from_url(os.getenv("REDIS_URL"))