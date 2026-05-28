from __future__ import annotations

import logging
import uuid
from contextvars import ContextVar
from datetime import datetime, timezone
from typing import Optional

import structlog

from .config import get_settings

_correlation_id: ContextVar[str] = ContextVar("correlation_id", default="")
_task_id: ContextVar[str] = ContextVar("task_id", default="")
_execution_id: ContextVar[str] = ContextVar("execution_id", default="")
_agent_name: ContextVar[str] = ContextVar("agent_name", default="")


def bind_log_context(
    *,
    correlation_id: Optional[str] = None,
    task_id: Optional[str] = None,
    execution_id: Optional[str] = None,
    agent_name: Optional[str] = None,
) -> str:
    cid = correlation_id or _correlation_id.get() or str(uuid.uuid4())
    _correlation_id.set(cid)
    if task_id is not None:
        _task_id.set(task_id)
    if execution_id is not None:
        _execution_id.set(execution_id)
    if agent_name is not None:
        _agent_name.set(agent_name)

    structlog.contextvars.bind_contextvars(
        correlation_id=cid,
        task_id=_task_id.get() or None,
        execution_id=_execution_id.get() or None,
        agent_name=_agent_name.get() or None,
    )
    return cid


def clear_log_context() -> None:
    structlog.contextvars.clear_contextvars()
    _correlation_id.set("")
    _task_id.set("")
    _execution_id.set("")
    _agent_name.set("")


def _ensure_standard_fields(_logger, _method_name, event_dict):
    event_dict.setdefault("timestamp", datetime.now(timezone.utc).isoformat())
    event_dict.setdefault("correlation_id", _correlation_id.get() or None)
    event_dict.setdefault("task_id", _task_id.get() or None)
    event_dict.setdefault("execution_id", _execution_id.get() or None)
    event_dict.setdefault("agent_name", _agent_name.get() or None)
    return event_dict


def configure_logging() -> None:
    settings = get_settings()

    logging.basicConfig(level=settings.LOG_LEVEL.upper())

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
            getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
        ),
        cache_logger_on_first_use=True,
    )


def get_logger() -> structlog.stdlib.BoundLogger:
    return structlog.get_logger(get_settings().SERVICE_NAME)

