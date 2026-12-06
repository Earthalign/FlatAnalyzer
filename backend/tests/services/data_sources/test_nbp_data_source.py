from __future__ import annotations

import asyncio

import httpx
import pytest

from app.models.price_record import PriceRecord
from app.services.data_sources.nbp_data_source import NbpWorkbookDataSource
from app.services.parsers.nbp_parser import NbpWorkbookParser

TEST_URL = "https://static.nbp.pl/test/ceny_mieszkan.xlsx"


def test_fetches_configured_workbook_and_parses_it(
    monkeypatch: pytest.MonkeyPatch,
    sample_records: list[PriceRecord],
) -> None:
    content = b"workbook content"

    def parse_workbook(workbook_content: bytes) -> list[PriceRecord]:
        assert workbook_content == content
        return sample_records

    monkeypatch.setattr(NbpWorkbookParser, "parse", parse_workbook)

    def respond(request: httpx.Request) -> httpx.Response:
        assert str(request.url) == TEST_URL
        return httpx.Response(200, content=content)

    source = NbpWorkbookDataSource(
        TEST_URL,
        transport=httpx.MockTransport(respond),
    )

    assert asyncio.run(source.fetch_records()) == sample_records


@pytest.mark.parametrize("status_code", [404, 503])
def test_http_errors_are_propagated(status_code: int) -> None:
    def respond(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status_code, request=request)

    source = NbpWorkbookDataSource(
        TEST_URL,
        transport=httpx.MockTransport(respond),
    )

    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(source.fetch_records())


def test_rejects_a_workbook_without_price_records(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(NbpWorkbookParser, "parse", lambda content: [])
    transport = httpx.MockTransport(
        lambda request: httpx.Response(200, content=b"empty workbook")
    )
    source = NbpWorkbookDataSource(TEST_URL, transport=transport)

    with pytest.raises(ValueError, match="contains no price records"):
        asyncio.run(source.fetch_records())
