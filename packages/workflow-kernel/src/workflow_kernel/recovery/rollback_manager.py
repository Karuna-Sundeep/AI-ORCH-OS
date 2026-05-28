from __future__ import annotations

from typing import Protocol

from ..engine.types import OrchestrationState
from ..models.recovery_payloads import RecoveryResult, RollbackRequest


class RollbackManager(Protocol):
    """
    Interface for milestone rollback/recovery.

    Implementations are responsible for restoring a workflow family or a specific
    task execution to a known safe checkpoint/milestone.
    """

    async def rollback_workflow_family(
        self, *, workflow_family_id: str, request: RollbackRequest
    ) -> RecoveryResult:
        ...

    async def rollback_task(
        self, *, task_id: str, request: RollbackRequest
    ) -> RecoveryResult:
        ...

    async def restore_state(
        self, *, checkpoint_id: str
    ) -> OrchestrationState:
        ...

