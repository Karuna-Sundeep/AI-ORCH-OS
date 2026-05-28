from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional

from ..events.audit_events import (
    ExecutionMetadata,
    RetryAttemptEvent,
    RollbackReadyEvent,
    StateTransitionEvent,
)
from ..state.task_states import TaskState
from ..transitions.rules import TransitionValidator


@dataclass
class WorkflowStateMachine:
    """
    Pure deterministic state machine for a single task execution.

    - Validates every state change against an explicit transition graph
    - Tracks retry count (no scheduling)
    - Emits Pydantic audit events for downstream audit trails
    """

    execution_id: str
    task_id: str
    parent_task_id: Optional[str] = None
    workflow_family: Optional[str] = None
    workflow_version: Optional[str] = None
    actor: Optional[str] = None

    state: TaskState = TaskState.PLANNED
    max_retries: int = 3

    _validator: TransitionValidator = field(default_factory=TransitionValidator, repr=False)
    _retry_count: int = field(default=0, init=False)
    _events: list[Any] = field(default_factory=list, init=False, repr=False)

    def _meta(self, metadata: Optional[dict[str, Any]] = None) -> ExecutionMetadata:
        return ExecutionMetadata(
            execution_id=self.execution_id,
            task_id=self.task_id,
            parent_task_id=self.parent_task_id,
            workflow_family=self.workflow_family,
            workflow_version=self.workflow_version,
            actor=self.actor,
            metadata=metadata or {},
        )

    @property
    def retry_count(self) -> int:
        return self._retry_count

    @property
    def events(self) -> list[Any]:
        return list(self._events)

    def transition(
        self,
        to_state: TaskState,
        *,
        metadata: Optional[dict[str, Any]] = None,
    ) -> StateTransitionEvent:
        self._validator.validate(self.state, to_state)
        from_state = self.state
        self.state = to_state

        ev = StateTransitionEvent(
            from_state=from_state,
            to_state=to_state,
            retry_count=self._retry_count,
            execution=self._meta(metadata),
        )
        self._events.append(ev)
        return ev

    def record_retry(
        self,
        *,
        reason: Optional[str] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> RetryAttemptEvent:
        # Retries are tracked independent of state changes; callers choose the transition.
        self._retry_count += 1

        ev = RetryAttemptEvent(
            state=self.state,
            attempt_number=self._retry_count,
            max_retries=self.max_retries,
            reason=reason,
            execution=self._meta(metadata),
        )
        self._events.append(ev)
        return ev

    def rollback_ready(
        self,
        *,
        reason: Optional[str] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> RollbackReadyEvent:
        ev = RollbackReadyEvent(
            state=self.state,
            ready=True,
            reason=reason,
            execution=self._meta(metadata),
        )
        self._events.append(ev)
        return ev

    def can_retry(self) -> bool:
        return self._retry_count < self.max_retries

