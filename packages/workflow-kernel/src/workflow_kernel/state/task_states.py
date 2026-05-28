from __future__ import annotations

import enum


class TaskState(str, enum.Enum):
    PLANNED = "PLANNED"
    READY = "READY"
    IN_PROGRESS = "IN_PROGRESS"
    VALIDATING = "VALIDATING"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"
    COMPLETE = "COMPLETE"
    AUDIT_REQUIRED = "AUDIT_REQUIRED"
    PAUSED = "PAUSED"

