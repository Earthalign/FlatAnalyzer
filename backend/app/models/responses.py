from pydantic import BaseModel, Field

from app.models.price_record import Market, PriceRecord, PriceType


class CityItem(BaseModel):
    """A city available in the price dataset."""

    city: str = Field(description="City display name")


class CitiesResponse(BaseModel):
    """The available cities and their count."""

    count: int = Field(ge=0, description="Number of cities")
    cities: list[CityItem] = Field(description="Available cities")


class PriceFiltersResponse(BaseModel):
    """Filters applied when selecting price records."""

    market: Market | None = Field(description="Applied market filter")
    price_type: PriceType | None = Field(description="Applied price type filter")
    year_from: int | None = Field(description="First year included in the results")
    year_to: int | None = Field(description="Last year included in the results")


class PriceRecordResponse(PriceRecord):
    """A price record with its negotiation percentage."""

    average_negotiation_pct: float | None = Field(
        description=(
            "Percentage difference between transaction and offer prices, "
            "relative to the offer price"
        )
    )


class PriceRecordsResponse(BaseModel):
    """Price records returned for a city and the filters used."""

    city: str = Field(description="City display name")
    filters: PriceFiltersResponse = Field(description="Filters used for the query")
    count: int = Field(ge=0, description="Number of returned records")
    records: list[PriceRecordResponse] = Field(description="Matching price records")
