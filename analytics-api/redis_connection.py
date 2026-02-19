import os
import redis
from dotenv import load_dotenv

load_dotenv()

redis_conn = redis.Redis.from_url(os.getenv("REDIS_URL"), decode_responses=True)
