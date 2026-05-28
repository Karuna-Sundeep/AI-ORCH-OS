from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class RetryDecision:
    retry: bool
    reason: Optional[str] = None
    next_attempt: int = 1


class RetryManager:
    """
    Coordinates deterministic retry decisions for failed executions or unsafe edits.

    Scaffold: no queueing, no external calls, no persistence.
    """

    def __init__(self, *, max_attempts: int = 3) -> None:
        self._max = max_attempts

    def decide(self, *, attempt: int, failure_reason: Optional[str] = None) -> RetryDecision:
        if attempt >= self._max:
            return RetryDecision(retry=False, reason="max_attempts_reached", next_attempt=attempt)
        return RetryDecision(retry=True, reason=failure_reason or "retryable_failure", next_attempt=attempt + 1)

