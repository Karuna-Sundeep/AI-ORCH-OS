from __future__ import annotations

import logging
import uuid
from contextvars import ContextVar
from datetime import datetime, timezone
from typing import Optional

import structlog


_correlation_id: ContextVar[str] = ContextVar("correlation_id", default="")


def bind_log_context(correlation_id: Optional[str] = None) -> str:
    cid = correlation_id or _correlation_id.get() or str(uuid.uuid4())
    _correlation_id.set(cid)
    structlog.contextvars.bind_contextvars(correlation_id=cid)
    return cid


def clear_log_context() -> None:
    structlog.contextvars.clear_contextvars()
    _correlation_id.set("")


def _ensure_standard_fields(_logger, _method_name, event_dict):
    event_dict.setdefault("timestamp", datetime.now(timezone.utc).isoformat())
    event_dict.setdefault("correlation_id", _correlation_id.get() or None)
    return event_dict


def configure_logging(level: str = "INFO") -> None:
    logging.basicConfig(level=level.upper())
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            _ensure_standard_fields,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso", utc=True),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(
            getattr(logging, level.upper(), logging.INFO)
        ),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str = "audit-engine") -> structlog.stdlib.BoundLogger:
    return structlog.get_logger(name)

