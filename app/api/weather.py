from fastapi import APIRouter, Depends, Query
from app.service.CacheService import CacheService
from app.api.deps import get_cache_service

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.get("/")
async def get_weather(
    city: str = Query(..., min_length=2),
    service: CacheService = Depends(get_cache_service),
):
    cache_key = f"weather:{city.lower()}"
    return await service.get_and_cache(
        key=cache_key,
        cityName=city,
    )
