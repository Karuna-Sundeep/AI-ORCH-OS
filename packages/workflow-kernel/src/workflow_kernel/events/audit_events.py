from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Literal, Optional

from pydantic import BaseModel, Field

from ..state.task_states import TaskState


class ExecutionMetadata(BaseModel):
    execution_id: str
    task_id: str
    parent_task_id: Optional[str] = None
    workflow_family: Optional[str] = None
    workflow_version: Optional[str] = None
    actor: Optional[str] = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class StateTransitionEvent(BaseModel):
    event_type: Literal["state_transition"] = "state_transition"
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    from_state: TaskState
    to_state: TaskState

    retry_count: int = 0
    execution: ExecutionMetadata


class RetryAttemptEvent(BaseModel):
    event_type: Literal["retry_attempt"] = "retry_attempt"
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    state: TaskState
    attempt_number: int
    max_retries: int
    reason: Optional[str] = None

    execution: ExecutionMetadata


class RollbackReadyEvent(BaseModel):
    event_type: Literal["rollback_ready"] = "rollback_ready"
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    state: TaskState
    ready: bool = True
    reason: Optional[str] = None

    execution: ExecutionMetadata

