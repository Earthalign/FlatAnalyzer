import logging
from contextlib import asynccontextmanager
from pathlib import Path

from app.config import settings
from app.exception_handlers import handle_nbp_workbook_error
from app.models.price_record import PriceRecord
from app.services.data_sources.nbp_data_source import NbpWorkbookDataSource
from app.services.parsers.exceptions import NbpWorkbookError
from app.services.price_service import PriceService
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi import Request
from .routers import cities, prices

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

frontend_dir = Path(__file__).parent.parent.parent / "frontend"


def create_app(records: list[PriceRecord] | None = None) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        logger.info("Starting %s v%s", settings.app_name, settings.app_version)
        source_records = records
        if source_records is None:
            try:
                source_records = await NbpWorkbookDataSource(
                    settings.nbp_dataset_url
                ).fetch_records()
            except NbpWorkbookError as exc:
                logger.exception("Could not initialize FlatAnalyzer from NBP data")
                raise

        price_service = PriceService(source_records)
        app.state.price_service = price_service
        logger.info(
            "FlatAnalyzer ready. Loaded %d price records.",
            len(price_service.records),
        )
        yield

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.add_exception_handler(
        NbpWorkbookError,
        handle_nbp_workbook_error,
    )

    app.include_router(cities.router)
    app.include_router(prices.router)

    @app.get("/api/health", tags=["health"], include_in_schema=False)
    async def health():
        return {"status": "ok"}

    @app.get("/")
    async def root():
        index_path = frontend_dir / "index.html"
        if index_path.exists():
            return FileResponse(index_path)
        return {
            "app": settings.app_name,
            "version": settings.app_version,
            "status": "online",
        }

    if frontend_dir.exists():
        app.mount("/", StaticFiles(directory=frontend_dir), name="frontend")

    return app


app = create_app()