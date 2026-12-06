from __future__ import annotations

from fastapi import APIRouter, Request

router = APIRouter(prefix="/api/cities", tags=["cities"])


@router.get("/", summary="List all available cities")
async def list_cities(request: Request):
    price_service = request.app.state.price_service
    cities = price_service.get_all_cities()
    return {
        "count": len(cities),
        "cities": cities,
    }
