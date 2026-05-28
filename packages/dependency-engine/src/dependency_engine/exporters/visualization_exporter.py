from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..core.dependency_graph import DependencyGraph


@dataclass(frozen=True)
class VisualizationExporter:
    """
    Scaffolded exporter for UI graph visualization.

    Exports to a JSON-compatible dict suitable for tools like React Flow or D3.
    """

    def to_json(self, graph: DependencyGraph) -> dict[str, Any]:
        nodes = []
        for node_id in graph.nodes():
            # Access stored node attributes if present.
            nodes.append({"id": node_id})

        edges = [{"source": u, "target": v} for (u, v) in graph.edges()]
        return {"nodes": nodes, "edges": edges}

