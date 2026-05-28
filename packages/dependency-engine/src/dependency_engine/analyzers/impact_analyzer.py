from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from ..core.dependency_graph import DependencyGraph


@dataclass(frozen=True)
class ImpactReport:
    node_id: str
    impacted_nodes: list[str]
    summary: Optional[str] = None


class ImpactAnalyzer:
    """
    Scaffolded blast-radius analyzer.

    Calculates downstream dependents (reachable nodes) for a given node.
    """

    def __init__(self, graph: DependencyGraph) -> None:
        self._graph = graph

    def blast_radius(self, node_id: str) -> ImpactReport:
        impacted = sorted(self._graph.downstream(node_id))
        return ImpactReport(
            node_id=node_id,
            impacted_nodes=impacted,
            summary=f"{len(impacted)} downstream nodes impacted",
        )

