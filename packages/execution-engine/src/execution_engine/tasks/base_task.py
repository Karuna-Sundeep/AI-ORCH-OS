from __future__ import annotations

import json
import logging
import math
from typing import Any, Optional

from celery import Task


log = logging.getLogger("execution_engine.task")


class BaseTask(Task):
    """
    Standardized Celery base task:
    - Structured failure logging
    - Deterministic retry policy (exponential backoff)

    Note: This does not implement any business logic and does not call external APIs.
    """

    autoretry_for: tuple[type[BaseException], ...] = ()
    retry_kwargs: dict[str, Any] = {"max_retries": 3}
    retry_backoff_base_seconds: int = 2
    retry_backoff_cap_seconds: int = 300
    retry_jitter: bool = False

    def _retry_countdown(self, retries: int) -> int:
        base = self.retry_backoff_base_seconds
        cap = self.retry_backoff_cap_seconds
        countdown = int(min(cap, base * (2 ** max(0, retries))))
        return countdown

    def on_failure(
        self,
        exc: BaseException,
        task_id: str,
        args: tuple[Any, ...],
        kwargs: dict[str, Any],
        einfo: Any,
    ) -> None:
        payload = {
            "event": "task_failure",
            "task_name": getattr(self, "name", None),
            "task_id": task_id,
            "retries": getattr(self.request, "retries", None),
            "exception": repr(exc),
        }
        log.error(json.dumps(payload, ensure_ascii=False))
        super().on_failure(exc, task_id, args, kwargs, einfo)

    def retry_with_backoff(
        self,
        exc: Optional[BaseException] = None,
        *,
        max_retries: Optional[int] = None,
        **kwargs: Any,
    ):
        retries = int(getattr(self.request, "retries", 0))
        countdown = self._retry_countdown(retries)

        # Celery's retry signature accepts countdown/max_retries/etc.
        return self.retry(
            exc=exc,
            countdown=countdown,
            max_retries=max_retries if max_retries is not None else self.retry_kwargs.get("max_retries", 3),
            **kwargs,
        )

