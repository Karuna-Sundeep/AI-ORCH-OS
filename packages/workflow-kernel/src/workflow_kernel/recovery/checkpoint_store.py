from __future__ import annotations

from typing import Protocol

from ..engine.types import OrchestrationState


class CheckpointStore(Protocol):
    """
    Persistent snapshot boundary for OrchestrationState checkpoints.

    Constraint: no filesystem/database implementation is provided yet.
    """

    async def save(self, *, checkpoint_id: str, state: OrchestrationState) -> None:
        ...

    async def load(self, *, checkpoint_id: str) -> OrchestrationState:
        ...

