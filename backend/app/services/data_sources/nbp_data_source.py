from __future__ import annotations

import logging

import httpx

from app.models.price_record import PriceRecord
from app.services.parsers.exceptions import NbpWorkbookStructureError
from app.services.parsers.nbp_parser import NbpWorkbookParser

logger = logging.getLogger(__name__)


class NbpWorkbookDataSource:
    def __init__(
        self,
        url: str,
        timeout: float = 30,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        self._url = url
        self._timeout = timeout
        self._transport = transport

    async def fetch_records(self) -> list[PriceRecord]:
        async with httpx.AsyncClient(
            timeout=self._timeout,
            transport=self._transport,
        ) as client:
            response = await client.get(self._url)
            response.raise_for_status()

        records = NbpWorkbookParser.parse(response.content)
        if not records:
            raise NbpWorkbookStructureError(
                f"NBP workbook at {self._url} contains no price records"
            )

        logger.info("Loaded %d price records from NBP BaRN", len(records))
        return records
