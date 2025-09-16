import redis
import json
from app.core.config import settings

r = redis.Redis.from_url(settings.REDIS_URL, decode_responses=True)

def cache_set(key: str, value, ttl: int = 60):
    r.set(key, json.dumps(value), ex=ttl)

def cache_get(key: str):
    data = r.get(key)
    return json.loads(data) if data else None
