from __future__ import annotations

import math
import re
from dataclasses import dataclass
from io import BytesIO

from openpyxl import load_workbook
from openpyxl.workbook.workbook import Workbook
from openpyxl.worksheet.worksheet import Worksheet

from app.models.price_record import Market, PriceRecord, PriceType

MARKET_SHEETS = {
    "Rynek pierwotny": Market.PRIMARY,
    "Rynek wtórny": Market.SECONDARY,
}
HISTORICAL_SHEET = "Ceny historyczne rynek wtórny"
QUARTERS = {"I": 1, "II": 2, "III": 3, "IV": 4}
PRICE_TYPE_LABELS = {
    PriceType.OFFER: {"ceny ofertowe", "offer prices"},
    PriceType.TRANSACTION: {"ceny transakcyjne", "transaction prices"},
}
CITY_SLUGS = {
    "Białystok": "bialystok",
    "Bydgoszcz": "bydgoszcz",
    "Gdańsk": "gdansk",
    "Gdynia": "gdynia",
    "Katowice": "katowice",
    "Kielce": "kielce",
    "Kraków": "krakow",
    "Lublin": "lublin",
    "Łódź": "lodz",
    "Olsztyn": "olsztyn",
    "Opole": "opole",
    "Poznań": "poznan",
    "Rzeszów": "rzeszow",
    "Szczecin": "szczecin",
    "Warszawa": "warszawa",
    "Wrocław": "wroclaw",
    "Zielona Góra": "zielona-gora",
}


@dataclass(frozen=True, slots=True)
class SheetContext:
    sheet: Worksheet
    market: Market
    header_row: int
    headers: tuple[object, ...]


@dataclass(frozen=True, slots=True)
class PriceBlock:
    price_type: PriceType
    period_column: int
    end_column: int


@dataclass(frozen=True, slots=True)
class CityColumn:
    index: int
    display: str
    slug: str


class NbpWorkbookParser:
    @classmethod
    def parse(cls, content: bytes) -> list[PriceRecord]:
        workbook = load_workbook(BytesIO(content), read_only=True, data_only=True)
        try:
            records = [
                record
                for sheet_name, market in MARKET_SHEETS.items()
                for record in cls._parse_sheet(
                    workbook,
                    sheet_name,
                    market,
                    (PriceType.OFFER, PriceType.TRANSACTION),
                )
            ]
            records.extend(
                cls._parse_sheet(
                    workbook,
                    HISTORICAL_SHEET,
                    Market.SECONDARY,
                    (PriceType.TRANSACTION,),
                )
            )
            return records
        finally:
            workbook.close()

    @classmethod
    def _parse_sheet(
        cls,
        workbook: Workbook,
        sheet_name: str,
        market: Market,
        price_types: tuple[PriceType, ...],
    ) -> list[PriceRecord]:
        if sheet_name not in workbook.sheetnames:
            raise ValueError(f"NBP workbook is missing the '{sheet_name}' sheet")

        sheet = workbook[sheet_name]
        header_row, headers = cls._find_headers(sheet, sheet_name)
        context = SheetContext(sheet, market, header_row, headers)
        price_blocks = cls._find_price_blocks(context, price_types)

        records: list[PriceRecord] = []
        for price_type in price_types:
            records.extend(cls._parse_price_block(context, price_blocks[price_type]))
        return records

    @classmethod
    def _find_price_blocks(
        cls,
        context: SheetContext,
        price_types: tuple[PriceType, ...],
    ) -> dict[PriceType, PriceBlock]:
        period_columns = cls._period_columns(context.headers)
        if context.sheet.title == HISTORICAL_SHEET:
            historical_block = cls._find_historical_price_block(
                context,
                price_types,
                period_columns,
            )
            return {historical_block.price_type: historical_block}

        price_blocks = cls._find_market_price_blocks(context, period_columns)
        missing_types = set(price_types) - price_blocks.keys()
        if missing_types:
            missing_names = ", ".join(
                sorted(price_type.value for price_type in missing_types)
            )
            raise ValueError(
                f"Missing price blocks in '{context.sheet.title}': {missing_names}"
            )
        return price_blocks

    @staticmethod
    def _period_columns(headers: tuple[object, ...]) -> list[int]:
        return [
            index
            for index, value in enumerate(headers)
            if isinstance(value, str) and value.strip().casefold() == "kwartał"
        ]

    @staticmethod
    def _find_historical_price_block(
        context: SheetContext,
        price_types: tuple[PriceType, ...],
        period_columns: list[int],
    ) -> PriceBlock:
        if len(period_columns) != 1 or len(price_types) != 1:
            raise ValueError(
                f"Expected one historical price block in '{context.sheet.title}'"
            )
        return PriceBlock(
            price_type=price_types[0],
            period_column=period_columns[0],
            end_column=len(context.headers),
        )

    @classmethod
    def _find_market_price_blocks(
        cls,
        context: SheetContext,
        period_columns: list[int],
    ) -> dict[PriceType, PriceBlock]:
        price_blocks: dict[PriceType, PriceBlock] = {}
        for index, period_column in enumerate(period_columns):
            end_column = (
                period_columns[index + 1]
                if index + 1 < len(period_columns)
                else len(context.headers)
            )
            price_type = cls._price_type_for_block(
                context,
                period_column,
                end_column,
            )
            if price_type is None:
                continue
            if price_type in price_blocks:
                raise ValueError(
                    f"Found multiple '{price_type.value}' price blocks "
                    f"in '{context.sheet.title}'"
                )
            price_blocks[price_type] = PriceBlock(
                price_type,
                period_column,
                end_column,
            )
        return price_blocks

    @staticmethod
    def _price_type_for_block(
        context: SheetContext,
        period_column: int,
        end_column: int,
    ) -> PriceType | None:
        headings = set()
        for row_number in range(max(1, context.header_row - 3), context.header_row):
            for column in range(period_column + 1, end_column + 1):
                value = context.sheet.cell(row=row_number, column=column).value
                if isinstance(value, str):
                    headings.add(value.strip().casefold())

        return next(
            (
                price_type
                for price_type, labels in PRICE_TYPE_LABELS.items()
                if headings & labels
            ),
            None,
        )

    @staticmethod
    def _find_headers(
        sheet: Worksheet,
        sheet_name: str,
    ) -> tuple[int, tuple[object, ...]]:
        for row_number, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            if any(
                isinstance(value, str)
                and value.strip().casefold() == "kwartał"
                for value in row
            ):
                return row_number, row
        raise ValueError(f"Could not find a 'Kwartał' header in '{sheet_name}'")

    @classmethod
    def _parse_price_block(
        cls,
        context: SheetContext,
        block: PriceBlock,
    ) -> list[PriceRecord]:
        city_columns = cls._city_columns(
            context.headers,
            block.period_column + 1,
            block.end_column,
        )
        records: list[PriceRecord] = []

        for row_number, row in enumerate(
            context.sheet.iter_rows(
                min_row=context.header_row + 1,
                values_only=True,
            ),
            start=context.header_row + 1,
        ):
            period = row[block.period_column]
            if period is None:
                continue
            year, quarter = cls._parse_period(
                period,
                context.sheet.title,
                row_number,
            )

            for city_column in city_columns:
                price = cls._parse_price(
                    row[city_column.index],
                    context.sheet.title,
                    row_number,
                    city_column.index + 1,
                )
                if price is None:
                    continue
                records.append(
                    PriceRecord(
                        city=city_column.slug,
                        city_display=city_column.display,
                        year=year,
                        quarter=quarter,
                        market=context.market,
                        price_type=block.price_type,
                        price_per_sqm=price,
                    )
                )
        return records

    @staticmethod
    def _city_columns(
        headers: tuple[object, ...],
        start_column: int,
        end_column: int,
    ) -> list[CityColumn]:
        columns: list[CityColumn] = []
        for column in range(start_column, end_column):
            value = headers[column]
            if not isinstance(value, str):
                continue

            city_display = re.sub(r"\*+$", "", value).strip()
            city_slug = CITY_SLUGS.get(city_display)
            if city_slug is not None:
                columns.append(CityColumn(column, city_display, city_slug))
        return columns

    @staticmethod
    def _parse_period(value: object, sheet_name: str, row_number: int) -> tuple[int, int]:
        if not isinstance(value, str):
            raise TypeError(
                f"Unexpected period in '{sheet_name}' row {row_number}: {value!r}"
            )

        parts = value.strip().split()
        if len(parts) != 2 or parts[0] not in QUARTERS:
            raise ValueError(
                f"Unexpected period in '{sheet_name}' row {row_number}: {value!r}"
            )
        try:
            year = int(parts[1])
        except ValueError as error:
            raise ValueError(
                f"Unexpected period in '{sheet_name}' row {row_number}: {value!r}"
            ) from error
        return year, QUARTERS[parts[0]]

    @staticmethod
    def _parse_price(
        value: object,
        sheet_name: str,
        row_number: int,
        column: int,
    ) -> float | None:
        if value is None or (
            isinstance(value, str) and value.strip() in {"", "-", "–", "—"}
        ):
            return None
        try:
            price = float(value)
        except (TypeError, ValueError) as error:
            raise ValueError(
                f"Unexpected price in '{sheet_name}' row {row_number}, "
                f"column {column}: {value!r}"
            ) from error
        if not math.isfinite(price) or price < 0:
            raise ValueError(
                f"Unexpected price in '{sheet_name}' row {row_number}, "
                f"column {column}: {value!r}"
            )
        return price or None
