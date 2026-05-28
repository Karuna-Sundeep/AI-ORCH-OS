from __future__ import annotations

import json
import logging
import os
from typing import Any

from celery import Celery

from ..queues.routing import QUEUES, TASK_ROUTES
from ..tasks import telemetry as _telemetry  # noqa: F401


class JsonLogFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            payload["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=False)


def configure_worker_logging(level: str = "INFO") -> None:
    root = logging.getLogger()
    root.setLevel(level.upper())
    handler = logging.StreamHandler()
    handler.setFormatter(JsonLogFormatter())
    root.handlers = [handler]


REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "execution_engine",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=["execution_engine.tasks"],
)

# Deterministic routing + queue isolation.
celery_app.conf.task_queues = QUEUES
celery_app.conf.task_routes = TASK_ROUTES
celery_app.conf.task_default_queue = "orchestration_queue"

# Robust worker behavior defaults.
celery_app.conf.broker_connection_retry_on_startup = True
celery_app.conf.worker_prefetch_multiplier = 1
celery_app.conf.task_acks_late = True
celery_app.conf.task_reject_on_worker_lost = True

# Ensure JSON serialization.
celery_app.conf.accept_content = ["json"]
celery_app.conf.task_serializer = "json"
celery_app.conf.result_serializer = "json"

# Configure logging when module is imported by workers.
configure_worker_logging(os.getenv("LOG_LEVEL", "INFO"))

