from __future__ import annotations

import pytest

from app.models.filters import ComparisonFilters, PriceFilters, SummaryFilters
from app.models.price_record import Market, PriceRecord, PriceType
from app.services.price_service import PriceService


@pytest.mark.parametrize(
    ("filters", "expected_prices"),
    [
        (PriceFilters(city="Warszawa"), [11800, 12700, 13900, 13100]),
        (PriceFilters(city="Kraków"), [11900, 13900]),
        (
            PriceFilters(city="Warszawa", market=Market.SECONDARY),
            [11800, 12700, 13900],
        ),
        (
            PriceFilters(city="Warszawa", price_type=PriceType.OFFER),
            [13900, 13100],
        ),
        (PriceFilters(city="Nieistniejące"), []),
    ],
)
def test_get_prices_filters_and_sorts_records(
    price_service: PriceService,
    filters: PriceFilters,
    expected_prices: list[int],
) -> None:
    records = price_service.get_prices(filters)

    assert [record.price_per_sqm for record in records] == expected_prices


@pytest.mark.parametrize(
    ("filters", "latest_price", "minimum", "maximum", "change"),
    [
        (
            SummaryFilters(city="Warszawa"),
            12700,
            11800,
            12700,
            7.63,
        ),
        (
            SummaryFilters(city="Kraków"),
            13900,
            11900,
            13900,
            16.81,
        ),
    ],
)
def test_compute_summary(
    price_service: PriceService,
    filters: SummaryFilters,
    latest_price: int,
    minimum: int,
    maximum: int,
    change: float,
) -> None:
    summary = price_service.compute_summary(filters)

    assert summary is not None
    assert summary.latest_price == latest_price
    assert summary.min_price == minimum
    assert summary.max_price == maximum
    assert summary.price_change_yoy == change


@pytest.mark.parametrize(
    ("year_from", "year_to", "expected_years"),
    [
        (2023, None, [2023, 2023, 2023]),
        (None, 2022, [2022]),
        (2022, 2023, [2022, 2023, 2023, 2023]),
        (2024, None, []),
    ],
)
def test_get_prices_applies_year_bounds(
    price_service: PriceService,
    year_from: int | None,
    year_to: int | None,
    expected_years: list[int],
) -> None:
    records = price_service.get_prices(
        PriceFilters(city="Warszawa", year_from=year_from, year_to=year_to)
    )

    assert [record.year for record in records] == expected_years


@pytest.mark.parametrize(
    (
        "offer_price",
        "transaction_price",
        "expected_percentage",
    ),
    [
        (130, 100, -23.08),
        (90, 100, 11.11),
        (130, None, None),
        (None, 100, None),
    ],
)
def test_get_average_negotiation_percentages(
    offer_price: int | None,
    transaction_price: int | None,
    expected_percentage: float | None,
) -> None:
    records = []
    for price_type, price in (
        (PriceType.OFFER, offer_price),
        (PriceType.TRANSACTION, transaction_price),
    ):
        if price is not None:
            records.append(
                PriceRecord(
                    city="Warszawa",
                    year=2024,
                    quarter=2,
                    market="secondary",
                    price_type=price_type,
                    price_per_sqm=price,
                )
            )
    service = PriceService(records)

    percentages = service.get_average_negotiation_percentages(
        PriceFilters(
            city="Warszawa",
            market=Market.SECONDARY,
            price_type=PriceType.TRANSACTION,
        )
    )

    expected = (
        {(Market.SECONDARY, 2024, 2): expected_percentage}
        if expected_percentage is not None
        else {}
    )
    assert percentages == expected


def test_get_all_cities_returns_unique_sorted_cities(
    price_service: PriceService,
) -> None:
    assert price_service.get_all_cities() == [
        {"city": "Kraków"},
        {"city": "Warszawa"},
    ]


def test_compute_summary_returns_none_without_matching_records(
    price_service: PriceService,
) -> None:
    assert price_service.compute_summary(SummaryFilters(city="Nieistniejące")) is None


def test_compute_summary_compares_the_latest_quarter_with_the_same_quarter_last_year() -> None:
    service = PriceService(
        [
            PriceRecord(
                city="Warszawa",
                year=2024,
                quarter=1,
                market="secondary",
                price_type="transaction",
                price_per_sqm=80,
            ),
            PriceRecord(
                city="Warszawa",
                year=2024,
                quarter=2,
                market="secondary",
                price_type="transaction",
                price_per_sqm=100,
            ),
            PriceRecord(
                city="Warszawa",
                year=2025,
                quarter=1,
                market="secondary",
                price_type="transaction",
                price_per_sqm=130,
            ),
            PriceRecord(
                city="Warszawa",
                year=2025,
                quarter=2,
                market="secondary",
                price_type="transaction",
                price_per_sqm=110,
            ),
        ]
    )

    summary = service.compute_summary(SummaryFilters(city="Warszawa"))

    assert summary is not None
    assert summary.price_change_yoy == 10.0


def test_compute_summary_returns_no_yearly_change_without_same_quarter_last_year() -> None:
    service = PriceService(
        [
            PriceRecord(
                city="Warszawa",
                year=2024,
                quarter=1,
                market="secondary",
                price_type="transaction",
                price_per_sqm=100,
            ),
            PriceRecord(
                city="Warszawa",
                year=2025,
                quarter=2,
                market="secondary",
                price_type="transaction",
                price_per_sqm=110,
            ),
        ]
    )

    summary = service.compute_summary(SummaryFilters(city="Warszawa"))

    assert summary is not None
    assert summary.price_change_yoy is None


def test_compare_cities_uses_latest_prices(price_service: PriceService) -> None:
    comparison = price_service.compare_cities(
        ComparisonFilters(city_a="Warszawa", city_b="Kraków")
    )

    assert comparison is not None
    assert comparison.difference_pln == -1200
    assert comparison.difference_pct == -8.63
    assert comparison.city_a.city == "Warszawa"
    assert comparison.city_b.city == "Kraków"
