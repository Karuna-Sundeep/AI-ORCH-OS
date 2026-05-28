from __future__ import annotations

import uuid

from fastapi import FastAPI
from starlette.requests import Request
from starlette.responses import Response

from .logger import bind_log_context, clear_log_context, configure_logging, get_logger


app = FastAPI(
    title="Audit Engine",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

configure_logging()
log = get_logger()


@app.middleware("http")
async def correlation_middleware(request: Request, call_next):
    incoming = request.headers.get("x-correlation-id")
    cid = bind_log_context(incoming or str(uuid.uuid4()))
    try:
        response: Response = await call_next(request)
        response.headers["x-correlation-id"] = cid
        return response
    finally:
        clear_log_context()


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.post("/run-audit")
async def run_audit(_: dict | None = None) -> dict:
    # Scaffold: will accept a context payload later.
    log.info("audit_run_requested")
    return {"status": "accepted"}

