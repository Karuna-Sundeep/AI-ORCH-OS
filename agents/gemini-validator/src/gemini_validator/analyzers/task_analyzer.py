from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True)
class TaskReadiness:
    ready: bool
    reason: Optional[str] = None
    missing_inputs: list[str] | None = None
    details: dict[str, Any] | None = None


class TaskAnalyzer:
    """
    Assesses whether a task is ready to proceed given current context.

    Scaffold: does not implement full readiness rules yet.
    """

    def analyze(self, *, task: dict[str, Any], context: dict[str, Any]) -> TaskReadiness:
        return TaskReadiness(ready=True, reason=None, missing_inputs=[], details={})

