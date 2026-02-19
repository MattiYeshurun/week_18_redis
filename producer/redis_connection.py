import os
from dotenv import load_dotenv
import redis

load_dotenv()

redis_conn = redis.Redis.from_url(os.getenv("REDIS_URL"), decode_responses=True)





