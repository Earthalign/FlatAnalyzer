from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class Market(Enum):
    PRIMARY = "primary"
    SECONDARY = "secondary"


class PriceType(Enum):
    OFFER = "offer"
    TRANSACTION = "transaction"


class PriceRecord(BaseModel):
    city: str = Field(description="City display name")
    year: int = Field(..., ge=2000, description="Calendar year")
    quarter: int = Field(..., ge=1, le=4, description="Quarter of the year")
    market: Market = Field(description="Housing market")
    price_type: PriceType = Field(description="Offer or transaction price")
    price_per_sqm: float = Field(
        gt=0,
        allow_inf_nan=False,
        description="Price per square meter in PLN",
    )
    source: str = Field(default="NBP", description="Data source")

    @property
    def period_label(self) -> str:
        return f"{self.year} Q{self.quarter}"


class PriceSummary(BaseModel):
    """Price statistics for one city, market, and price type."""

    city: str = Field(description="City display name")
    market: Market = Field(description="Housing market")
    price_type: PriceType = Field(description="Price type")
    latest_price: float = Field(description="Most recent price per square meter")
    latest_year: int = Field(description="Year of the most recent price")
    latest_quarter: int = Field(description="Quarter of the most recent price")
    min_price: float = Field(description="Lowest price in the selected records")
    max_price: float = Field(description="Highest price in the selected records")
    price_change_yoy: float | None = Field(
        default=None,
        description="Year-over-year percentage change for the same quarter",
    )
    records_count: int = Field(description="Number of records in the summary")
    available_years: list[int] = Field(description="Years with available records")

    @classmethod
    def from_records(
        cls,
        records: list[PriceRecord],
    ) -> PriceSummary:
        latest = records[-1]
        prices = [record.price_per_sqm for record in records]
        previous_year_record = next(
            (
                record
                for record in records
                if record.year == latest.year - 1
                and record.quarter == latest.quarter
            ),
            None,
        )
        price_change_yoy = (
            round(
                (
                    latest.price_per_sqm - previous_year_record.price_per_sqm
                )
                / previous_year_record.price_per_sqm
                * 100,
                2,
            )
            if previous_year_record is not None
            else None
        )

        return cls(
            city=latest.city,
            market=latest.market,
            price_type=latest.price_type,
            latest_price=latest.price_per_sqm,
            latest_year=latest.year,
            latest_quarter=latest.quarter,
            min_price=min(prices),
            max_price=max(prices),
            price_change_yoy=price_change_yoy,
            records_count=len(records),
            available_years=sorted({record.year for record in records}),
        )


class PriceComparison(BaseModel):
    """Latest-price comparison between two cities."""

    city_a: PriceSummary = Field(description="Summary for the first city")
    city_b: PriceSummary = Field(description="Summary for the second city")
    difference_pln: float = Field(
        description="Latest price in city A minus latest price in city B, in PLN"
    )
    difference_pct: float = Field(
        description="Price difference as a percentage of city B's latest price"
    )
