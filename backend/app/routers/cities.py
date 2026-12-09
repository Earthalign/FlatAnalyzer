from __future__ import annotations

from fastapi import APIRouter, Request

from app.models.responses import CitiesResponse

router = APIRouter(prefix="/api/cities", tags=["cities"])


@router.get(
    "/",
    summary="List all available cities",
    description="Returns the unique cities present in the loaded price data.",
    response_model=CitiesResponse,
)
def list_cities(request: Request):
    price_service = request.app.state.price_service
    cities = price_service.get_all_cities()
    return {
        "count": len(cities),
        "cities": cities,
    }
