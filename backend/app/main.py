"""FastAPI application factory.

The API is a thin delivery layer over the kernel + application + domain layers.
"""

from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.router import api_router
from app.infrastructure.config.pydantic_config import get_config
from app.infrastructure.logging import configure_logging, get_logger
from app.kernel.container import Container

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    config = get_config()
    configure_logging(config)
    logger.info("chimera.startup", version="1.0.0", env=config.environment)

    container = Container(config)
    app.state.container = container
    await container.startup()

    yield

    await container.close()
    logger.info("chimera.shutdown")


def create_app() -> FastAPI:
    config = get_config()
    app = FastAPI(
        title="Chimera V1",
        version="1.0.0",
        description="Opportunity Intelligence Platform",
        docs_url="/docs" if not config.is_production else None,
        redoc_url="/redoc" if not config.is_production else None,
        openapi_url="/openapi.json" if not config.is_production else None,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def logging_middleware(request: Request, call_next: Any) -> Any:
        import time

        start = time.perf_counter()
        response = await call_next(request)
        latency = (time.perf_counter() - start) * 1000
        logger.info(
            "http.request",
            method=request.method,
            path=request.url.path,
            status=response.status_code,
            latency_ms=round(latency, 2),
        )
        return response

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.error("http.error", path=request.url.path, error=str(exc), exc_info=True)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Internal server error"},
        )

    app.include_router(api_router)

    @app.get("/", include_in_schema=False)
    async def root() -> dict[str, str]:
        return {"message": "Chimera V1", "docs": "/docs", "health": "/api/v1/health"}

    return app


app = create_app()
