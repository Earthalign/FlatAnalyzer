from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request

from app.models.filters import ComparisonFilters, PriceFilters, SummaryFilters
from app.models.price_record import (
    PriceComparison,
    PriceRecord,
    PriceSummary,
    PriceType,
)
from app.models.responses import PriceRecordsResponse

router = APIRouter(prefix="/api/prices", tags=["prices"])


@router.get(
    "/",
    summary="Get historical price records for a city",
    description=(
        "Returns matching price records and the filters used. "
        "Transaction records include a negotiation percentage when offer data "
        "is available."
    ),
    response_model=PriceRecordsResponse,
)
def get_prices(
    request: Request,
    filters: Annotated[PriceFilters, Depends()],
):
    price_service = request.app.state.price_service

    if (
        filters.year_from is not None
        and filters.year_to is not None
        and filters.year_from > filters.year_to
    ):
        raise HTTPException(
            status_code=400,
            detail="Parameter 'year_from' cannot be greater than 'year_to'",
        )

    records = price_service.get_prices(filters)
    if not records:
        raise HTTPException(
            status_code=404,
            detail=f"No data found for city='{filters.city}' with given filters.",
        )
    average_negotiation_percentages = (
        price_service.get_average_negotiation_percentages(filters)
    )

    def serialize_record(record: PriceRecord) -> dict:
        data = record.model_dump()
        data["average_negotiation_pct"] = (
            average_negotiation_percentages.get(
                (record.market, record.year, record.quarter)
            )
            if record.price_type == PriceType.TRANSACTION
            else None
        )
        return data

    return {
        "city": filters.city,
        "filters": {
            "market": filters.market,
            "price_type": filters.price_type,
            "year_from": filters.year_from,
            "year_to": filters.year_to,
        },
        "count": len(records),
        "records": [serialize_record(record) for record in records],
    }


@router.get(
    "/summary",
    summary="Get price summary / statistics for a city",
    description=(
        "Returns the latest, minimum, and maximum prices, with a year-over-year "
        "change when the same quarter is available for the previous year."
    ),
    response_model=PriceSummary,
)
def get_price_summary(
    request: Request,
    filters: Annotated[SummaryFilters, Depends()],
):
    price_service = request.app.state.price_service
    summary = price_service.compute_summary(filters)
    if summary is None:
        raise HTTPException(
            status_code=404,
            detail=f"No data found for city='{filters.city}'.",
        )
    return summary.model_dump()


@router.get(
    "/compare",
    summary="Compare prices between two cities",
    description=(
        "Compares the latest available prices for two different cities."
    ),
    response_model=PriceComparison,
)
def compare_cities(
    request: Request,
    filters: Annotated[ComparisonFilters, Depends()],
):
    if filters.city_a.strip().casefold() == filters.city_b.strip().casefold():
        raise HTTPException(
            status_code=400,
            detail="'city_a' and 'city_b' are the same",
        )

    price_service = request.app.state.price_service
    comparison = price_service.compare_cities(filters)
    if comparison is None:
        raise HTTPException(
            status_code=404,
            detail=f"No data for cities '{filters.city_a}' or '{filters.city_b}'.",
        )
    return comparison.model_dump()
