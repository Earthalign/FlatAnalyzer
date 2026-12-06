from __future__ import annotations

from dataclasses import replace

from app.models.filters import ComparisonFilters, PriceFilters, SummaryFilters
from app.models.price_record import (
    PriceComparison,
    PriceRecord,
    PriceSummary,
    PriceType,
)


class PriceService:
    def __init__(self, records: list[PriceRecord]) -> None:
        self._records = records

    @property
    def records(self) -> list[PriceRecord]:
        return self._records

    def get_all_cities(self) -> list[dict]:
        seen: dict[str, str] = {}
        for record in self.records:
            if record.city not in seen:
                seen[record.city] = record.city_display
        return [{"slug": slug, "display": display} for slug, display in sorted(seen.items())]

    def get_prices(self, filters: PriceFilters) -> list[PriceRecord]:
        matching_records = (
            record for record in self.records if filters.matches(record)
        )
        return sorted(
            matching_records,
            key=lambda record: (record.year, record.quarter),
        )

    def get_average_negotiation_percentages(
        self,
        filters: PriceFilters,
    ) -> dict[tuple[str, int, int], float]:
        records = self.get_prices(replace(filters, price_type=None))
        prices_by_period: dict[tuple[str, int, int], dict[str, float]] = {}

        for record in records:
            period_key = (record.market, record.year, record.quarter)
            period_prices = prices_by_period.setdefault(period_key, {})
            period_prices[record.price_type] = record.price_per_sqm

        percentages: dict[tuple[str, int, int], float] = {}
        for period_key, prices in prices_by_period.items():
            offer_price = prices.get(PriceType.OFFER)
            transaction_price = prices.get(PriceType.TRANSACTION)
            if offer_price is None or transaction_price is None:
                continue

            percentages[period_key] = round(
                (transaction_price - offer_price) / offer_price * 100,
                2,
            )

        return percentages

    def compute_summary(self, filters: SummaryFilters) -> PriceSummary | None:
        price_filters = PriceFilters(
            city=filters.city,
            market=filters.market,
            price_type=filters.price_type,
        )
        records = self.get_prices(price_filters)
        if not records:
            return None

        return PriceSummary.from_records(records)

    def compare_cities(self, filters: ComparisonFilters) -> PriceComparison | None:
        city_a = self.compute_summary(
            SummaryFilters(
                city=filters.city_a,
                market=filters.market,
                price_type=filters.price_type,
            )
        )
        city_b = self.compute_summary(
            SummaryFilters(
                city=filters.city_b,
                market=filters.market,
                price_type=filters.price_type,
            )
        )

        if city_a is None or city_b is None:
            return None

        difference = round(city_a.latest_price - city_b.latest_price, 2)
        difference_percent = round((difference / city_b.latest_price) * 100, 2)
        return PriceComparison(
            city_a=city_a,
            city_b=city_b,
            difference_pln=difference,
            difference_pct=difference_percent,
        )
