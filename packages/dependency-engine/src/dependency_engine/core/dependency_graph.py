from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, Optional

import networkx as nx

from .graph_models import GraphEdge, GraphNode


@dataclass
class DependencyGraph:
    """
    Deterministic wrapper around a directed dependency graph.

    Node ids are treated as stable identifiers. Edges are directed from
    `from_node_id` -> `to_node_id` (meaning: from depends on/to impacts from).
    """

    _g: nx.DiGraph = field(default_factory=nx.DiGraph, repr=False)

    def add_node(self, node: GraphNode) -> None:
        self._g.add_node(node.node_id, **node.model_dump(mode="json"))

    def add_edge(self, edge: GraphEdge) -> None:
        self._g.add_edge(edge.from_node_id, edge.to_node_id, **edge.model_dump(mode="json"))

    def has_node(self, node_id: str) -> bool:
        return self._g.has_node(node_id)

    def nodes(self) -> list[str]:
        return list(self._g.nodes)

    def edges(self) -> list[tuple[str, str]]:
        return list(self._g.edges)

    def find_paths(self, source: str, target: str, *, cutoff: Optional[int] = None) -> list[list[str]]:
        """
        Return all simple paths from source to target (deterministic order as returned by NetworkX).
        """

        return list(nx.all_simple_paths(self._g, source=source, target=target, cutoff=cutoff))

    def downstream(self, node_id: str) -> set[str]:
        """
        Return all nodes reachable from node_id (i.e., downstream dependents).
        """

        return set(nx.descendants(self._g, node_id))

