import pytest
from pydantic import ValidationError

from app.models.price_record import PriceRecord


@pytest.mark.parametrize("price", [0, -1, float("inf"), float("nan")])
def test_price_record_rejects_non_positive_or_non_finite_prices(price: float) -> None:
    with pytest.raises(ValidationError):
        PriceRecord(
            city="warszawa",
            city_display="Warszawa",
            year=2026,
            quarter=1,
            market="secondary",
            price_type="transaction",
            price_per_sqm=price,
        )


def test_price_record_accepts_years_after_2030() -> None:
    record = PriceRecord(
        city="warszawa",
        city_display="Warszawa",
        year=2031,
        quarter=1,
        market="secondary",
        price_type="transaction",
        price_per_sqm=10000,
    )

    assert record.year == 2031
