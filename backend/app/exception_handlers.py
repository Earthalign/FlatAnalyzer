import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from app.services.parsers.exceptions import NbpWorkbookError

logger = logging.getLogger(__name__)


async def handle_nbp_workbook_error(
    request: Request,
    exc: NbpWorkbookError,
) -> JSONResponse:
    logger.error("Invalid NBP workbook data: %s", exc)
    return JSONResponse(
        status_code=503,
        content={
            "detail": "The NBP workbook is temporarily unavailable or invalid."
        },
    )
