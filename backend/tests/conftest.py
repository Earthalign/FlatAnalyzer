from __future__ import annotations

import pytest

from app.models.price_record import PriceRecord
from app.services.price_service import PriceService


@pytest.fixture
def sample_records() -> list[PriceRecord]:
    return [
        PriceRecord(
            city="warszawa",
            city_display="Warszawa",
            year=2022,
            quarter=1,
            market="secondary",
            price_type="transaction",
            price_per_sqm=11800,
        ),
        PriceRecord(
            city="warszawa",
            city_display="Warszawa",
            year=2023,
            quarter=1,
            market="secondary",
            price_type="transaction",
            price_per_sqm=12700,
        ),
        PriceRecord(
            city="warszawa",
            city_display="Warszawa",
            year=2023,
            quarter=1,
            market="secondary",
            price_type="offer",
            price_per_sqm=13900,
        ),
        PriceRecord(
            city="warszawa",
            city_display="Warszawa",
            year=2023,
            quarter=1,
            market="primary",
            price_type="offer",
            price_per_sqm=13100,
        ),
        PriceRecord(
            city="krakow",
            city_display="Kraków",
            year=2023,
            quarter=1,
            market="secondary",
            price_type="transaction",
            price_per_sqm=11900,
        ),
        PriceRecord(
            city="krakow",
            city_display="Kraków",
            year=2024,
            quarter=1,
            market="secondary",
            price_type="transaction",
            price_per_sqm=13900,
        ),
    ]


@pytest.fixture
def price_service(sample_records: list[PriceRecord]) -> PriceService:
    return PriceService(sample_records)
