from dataclasses import dataclass

from app.models.price_record import Market, PriceRecord, PriceType


@dataclass(frozen=True, slots=True)
class PriceFilters:
    city: str
    market: Market | None = None
    price_type: PriceType | None = None
    year_from: int | None = None
    year_to: int | None = None

    def matches(self, record: PriceRecord) -> bool:
        return (
            record.city.strip().casefold() == self.city.strip().casefold()
            and (self.market is None or record.market == self.market)
            and (self.price_type is None or record.price_type == self.price_type)
            and (self.year_from is None or record.year >= self.year_from)
            and (self.year_to is None or record.year <= self.year_to)
        )


@dataclass(frozen=True, slots=True)
class SummaryFilters:
    city: str
    market: Market = Market.SECONDARY
    price_type: PriceType = PriceType.TRANSACTION


@dataclass(frozen=True, slots=True)
class ComparisonFilters:
    city_a: str
    city_b: str
    market: Market = Market.SECONDARY
    price_type: PriceType = PriceType.TRANSACTION
