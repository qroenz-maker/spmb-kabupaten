import redis
import os

r = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=6379,
    db=0
)

MAX_ACTIVE = 200

def masuk_queue(user_id, priority=2):
    r.zadd("spmb_queue", {user_id: priority})

def get_active_count():
    return r.zcard("spmb_queue")

def keluar_queue(user_id):
    r.zrem("spmb_queue", user_id)
