# services/cache_service.py

import json
import os
from redis.asyncio import Redis
from app.service.export import Export
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("API_KEY")

class CacheService:

    def __init__(self, redis: Redis):
        self.redis = redis
        self.api = Export(api_key=API_KEY)

    async def get_and_cache(self, key: str,cityName:str) -> dict:
        cached = await self.redis.get(key)
        if cached:
            return json.loads(cached)
        
        data = await self.api.fetch_data(city_name=cityName)

        await self.redis.set(
            key,
            json.dumps(data),
            ex=300  
        )
        return data
