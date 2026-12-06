from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class Market(str, Enum):
    PRIMARY = "primary"
    SECONDARY = "secondary"


class PriceType(str, Enum):
    OFFER = "offer"
    TRANSACTION = "transaction"


class PriceRecord(BaseModel):
    city: str = Field(description="City slug")
    city_display: str = Field(description="City display name")
    year: int = Field(..., ge=2000)
    quarter: int = Field(..., ge=1, le=4)
    market: Market
    price_type: PriceType
    price_per_sqm: float = Field(
        gt=0,
        allow_inf_nan=False,
        description="Price per square meter in PLN",
    )
    source: str = "NBP"

    model_config = ConfigDict(use_enum_values=True)

    @property
    def period_label(self) -> str:
        return f"{self.year} Q{self.quarter}"


class PriceSummary(BaseModel):
    city: str
    city_display: str
    market: Market
    price_type: PriceType
    latest_price: float
    latest_year: int
    latest_quarter: int
    min_price: float
    max_price: float
    price_change_yoy: float | None = Field(default=None)
    records_count: int
    available_years: list[int]

    model_config = ConfigDict(use_enum_values=True)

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
            city_display=latest.city_display,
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
    city_a: PriceSummary
    city_b: PriceSummary
    difference_pln: float
    difference_pct: float
