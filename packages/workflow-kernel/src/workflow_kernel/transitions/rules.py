from __future__ import annotations

from dataclasses import dataclass
from typing import FrozenSet

from ..state.task_states import TaskState


class IllegalTransitionError(ValueError):
    def __init__(self, from_state: TaskState, to_state: TaskState) -> None:
        super().__init__(f"Illegal transition: {from_state.value} -> {to_state.value}")
        self.from_state = from_state
        self.to_state = to_state


@dataclass(frozen=True)
class TransitionRules:
    """
    Deterministic state transition graph.

    The graph is intentionally explicit and closed: any missing edge is illegal.
    """

    allowed: dict[TaskState, FrozenSet[TaskState]]

    @staticmethod
    def default() -> "TransitionRules":
        return TransitionRules(
            allowed={
                TaskState.PLANNED: frozenset(
                    {TaskState.READY, TaskState.PAUSED, TaskState.BLOCKED}
                ),
                TaskState.READY: frozenset(
                    {TaskState.IN_PROGRESS, TaskState.PAUSED, TaskState.BLOCKED}
                ),
                TaskState.IN_PROGRESS: frozenset(
                    {
                        TaskState.VALIDATING,
                        TaskState.FAILED,
                        TaskState.BLOCKED,
                        TaskState.PAUSED,
                    }
                ),
                TaskState.VALIDATING: frozenset(
                    {TaskState.COMPLETE, TaskState.AUDIT_REQUIRED, TaskState.FAILED}
                ),
                TaskState.AUDIT_REQUIRED: frozenset(
                    {TaskState.COMPLETE, TaskState.FAILED, TaskState.BLOCKED}
                ),
                TaskState.FAILED: frozenset(
                    {TaskState.READY, TaskState.BLOCKED, TaskState.PAUSED}
                ),
                TaskState.BLOCKED: frozenset({TaskState.READY, TaskState.PAUSED}),
                TaskState.PAUSED: frozenset({TaskState.READY, TaskState.BLOCKED}),
                TaskState.COMPLETE: frozenset(),
            }
        )


class TransitionValidator:
    def __init__(self, rules: TransitionRules | None = None) -> None:
        self._rules = rules or TransitionRules.default()

    def allowed_next(self, state: TaskState) -> FrozenSet[TaskState]:
        return self._rules.allowed.get(state, frozenset())

    def validate(self, from_state: TaskState, to_state: TaskState) -> None:
        allowed = self.allowed_next(from_state)
        if to_state not in allowed:
            raise IllegalTransitionError(from_state, to_state)

