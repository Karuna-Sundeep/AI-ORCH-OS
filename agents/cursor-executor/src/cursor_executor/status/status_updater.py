from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


ExecutorState = Literal["queued", "running", "succeeded", "failed", "paused", "canceled"]
CoreTaskState = Literal[
    "PLANNED",
    "READY",
    "IN_PROGRESS",
    "VALIDATING",
    "FAILED",
    "BLOCKED",
    "COMPLETE",
    "AUDIT_REQUIRED",
    "PAUSED",
]


@dataclass(frozen=True)
class StatusUpdater:
    """
    Translates executor-level states into core workflow task states.

    Constraint: this does not import the workflow-kernel package yet.
    """

    def map_state(self, executor_state: ExecutorState) -> CoreTaskState:
        mapping: dict[str, CoreTaskState] = {
            "queued": "READY",
            "running": "IN_PROGRESS",
            "succeeded": "VALIDATING",
            "failed": "FAILED",
            "paused": "PAUSED",
            "canceled": "FAILED",
        }
        return mapping[executor_state]

