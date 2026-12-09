from __future__ import annotations

from io import BytesIO

import pytest
from openpyxl import Workbook

from app.models.price_record import Market, PriceType
from app.services.parsers.exceptions import NbpPeriodParseError, NbpPriceParseError
from app.services.parsers.nbp_parser import NbpWorkbookParser


def create_workbook() -> bytes:
    workbook = Workbook()
    workbook.remove(workbook.active)

    for sheet_name, prices in (
        (
            "Rynek pierwotny",
            ((17000, 16000, 15000, 14000), (18000, 16500, 15500, 14500)),
        ),
        (
            "Rynek wtórny",
            ((13000, 12000, 11000, 10000), (13500, 12500, 11500, 10500)),
        ),
    ):
        sheet = workbook.create_sheet(sheet_name)
        sheet.cell(row=4, column=2, value="Ceny ofertowe")
        sheet.cell(row=4, column=25, value="Ceny transakcyjne")
        for column, city in ((2, "Kraków"), (3, "Warszawa"), (19, "7 miast")):
            sheet.cell(row=7, column=column, value=city)
        for column, city in ((25, "Kraków"), (26, "Warszawa"), (42, "7 miast")):
            sheet.cell(row=7, column=column, value=city)
        sheet.cell(row=7, column=1, value="Kwartał")
        sheet.cell(row=7, column=24, value="Kwartał")

        if sheet_name == "Rynek wtórny":
            sheet.cell(row=4, column=48, value="Indeks hedoniczny ceny m kw. (q-o-q)")
            sheet.cell(row=4, column=69, value="Indeks hedoniczny ceny m kw. (y-o-y)")
            sheet.cell(row=7, column=47, value="Kwartał")
            sheet.cell(row=7, column=68, value="Kwartał")

        for row_number, (quarter, values) in enumerate(
            (("III 2026", prices[0]), ("IV 2026", prices[1])),
            start=8,
        ):
            sheet.cell(row=row_number, column=1, value=quarter)
            sheet.cell(row=row_number, column=24, value=quarter)
            for column, price in zip((2, 3, 25, 26), values):
                sheet.cell(row=row_number, column=column, value=price)

    historical = workbook.create_sheet("Ceny historyczne rynek wtórny")
    historical.cell(row=8, column=1, value="Kwartał")
    historical.cell(row=8, column=9, value="Kraków")
    historical.cell(row=8, column=17, value="Warszawa")
    historical.cell(row=9, column=1, value="I 2000")
    historical.cell(row=9, column=17, value=2500)

    output = BytesIO()
    workbook.save(output)
    return output.getvalue()


def test_parses_prices_from_all_markets_and_price_types():
    records = NbpWorkbookParser.parse(create_workbook())

    assert len(records) == 17
    assert all(
        record.city not in {"10 miast", "6 miast bez Warszawy", "7 miast"}
        for record in records
    )
    latest_record = next(
        record
        for record in records
        if record.city == "Kraków"
        and record.market is Market.SECONDARY
        and record.price_type is PriceType.TRANSACTION
        and record.year == 2026
        and record.quarter == 4
    )
    assert latest_record.city == "Kraków"
    assert latest_record.price_per_sqm == 11500
    historical_record = next(
        record
        for record in records
        if record.city == "Warszawa" and record.year == 2000 and record.quarter == 1
    )
    assert historical_record.market is Market.SECONDARY
    assert historical_record.price_type is PriceType.TRANSACTION
    assert historical_record.price_per_sqm == 2500


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("I 2026", (2026, 1)),
        ("II 2026", (2026, 2)),
        ("III 2026", (2026, 3)),
        ("IV 2026", (2026, 4)),
    ],
)
def test_parses_quarter_labels(value: str, expected: tuple[int, int]) -> None:
    assert NbpWorkbookParser._parse_period(value, "test sheet", 1) == expected


@pytest.mark.parametrize("value", [None, "", " ", "-", "–", "—", 0])
def test_skips_empty_prices(value: object) -> None:
    assert NbpWorkbookParser._parse_price(value, "test sheet", 1, 1) is None


@pytest.mark.parametrize("value", ["not a price", -1, float("nan"), float("inf")])
def test_rejects_invalid_prices(value: object) -> None:
    with pytest.raises(NbpPriceParseError, match="Unexpected price"):
        NbpWorkbookParser._parse_price(value, "test sheet", 1, 1)


@pytest.mark.parametrize("value", [None, "", "2026", "XV 2026"])
def test_rejects_invalid_periods(value: object) -> None:
    with pytest.raises(NbpPeriodParseError, match="Unexpected period"):
        NbpWorkbookParser._parse_period(value, "test sheet", 1)
