from __future__ import annotations

from typing import Protocol

from ..core.dependency_graph import DependencyGraph


class GraphRepository(Protocol):
    """
    Abstract persistence boundary for saving/loading dependency graphs.

    Constraint: no database implementation is provided yet.
    """

    async def save(self, *, key: str, graph: DependencyGraph) -> None:
        ...

    async def load(self, *, key: str) -> DependencyGraph:
        ...

