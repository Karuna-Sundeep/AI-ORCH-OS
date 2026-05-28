from __future__ import annotations

import uuid

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.requests import Request
from starlette.responses import Response

import sys
from pathlib import Path

from core.config import get_settings
from core.logger import bind_log_context, clear_log_context, configure_logging, get_logger


def create_app() -> FastAPI:
    settings = get_settings()

    configure_logging()
    log = get_logger()
    log.info("app_init", service=settings.SERVICE_NAME)

    # Ensure `src/` package imports work when running `uvicorn main:app`.
    src_path = str(Path(__file__).resolve().parent / "src")
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

    app = FastAPI(
        title="AI Orchestrator API",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    allow_origins_raw = settings.CORS_ALLOW_ORIGINS or "*"
    allow_origins = (
        ["*"]
        if allow_origins_raw.strip() == "*"
        else [o.strip() for o in allow_origins_raw.split(",") if o.strip()]
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def correlation_middleware(request: Request, call_next):
        incoming = request.headers.get("x-correlation-id")
        cid = bind_log_context(correlation_id=incoming or str(uuid.uuid4()))
        try:
            response: Response = await call_next(request)
            response.headers["x-correlation-id"] = cid
            return response
        finally:
            clear_log_context()

    @app.get("/health")
    async def health() -> dict:
        return {"status": "ok"}

    # API routes (pipeline orchestrator + callbacks)
    from orchestrator_api.api.routes import execution_router

    app.include_router(execution_router)

    return app


app = create_app()

