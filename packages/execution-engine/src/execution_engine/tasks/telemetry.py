from __future__ import annotations

import json
import logging
import time
from datetime import datetime, timezone
from typing import Any, Optional

from celery.signals import task_failure, task_postrun, task_prerun


log = logging.getLogger("execution_engine.telemetry")


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _get_context(task) -> dict[str, Any]:
    req = getattr(task, "request", None)
    headers = getattr(req, "headers", None) or {}
    return {
        "correlation_id": headers.get("correlation_id") or headers.get("x-correlation-id"),
        "execution_id": headers.get("execution_id"),
        "task_id": getattr(req, "id", None),
        "task_name": getattr(task, "name", None),
        "queue": getattr(req, "delivery_info", {}).get("routing_key") if req else None,
    }


@task_prerun.connect
def on_task_prerun(task_id: str, task, args, kwargs, **_extras):  # type: ignore[no-untyped-def]
    started = time.time()
    setattr(task.request, "_telemetry_start", started)
    payload = {
        "event_type": "celery_task_prerun",
        "timestamp": _now_iso(),
        "status": "started",
        "lineage": _get_context(task),
    }
    log.info(json.dumps(payload, ensure_ascii=False))


@task_postrun.connect
def on_task_postrun(task_id: str, task, args, kwargs, retval, state, **_extras):  # type: ignore[no-untyped-def]
    start = getattr(task.request, "_telemetry_start", None)
    duration_ms: Optional[int] = None
    if isinstance(start, (int, float)):
        duration_ms = int((time.time() - start) * 1000)

    payload = {
        "event_type": "celery_task_postrun",
        "timestamp": _now_iso(),
        "status": state,
        "duration_ms": duration_ms,
        "lineage": _get_context(task),
    }
    log.info(json.dumps(payload, ensure_ascii=False))


@task_failure.connect
def on_task_failure(task_id: str, exception, traceback, einfo, sender=None, **_extras):  # type: ignore[no-untyped-def]
    task = sender
    payload = {
        "event_type": "celery_task_failure",
        "timestamp": _now_iso(),
        "status": "FAILURE",
        "exception": repr(exception),
        "lineage": _get_context(task) if task else {"task_id": task_id},
    }
    log.error(json.dumps(payload, ensure_ascii=False))

