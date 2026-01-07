from fastapi import Depends
from redis.asyncio import Redis

from app.core.redis import redis
from app.service.CacheService import CacheService

def get_cache_service(
    redis_client: Redis = Depends(lambda: redis),
) -> CacheService:
    return CacheService(redis_client)
