from __future__ import annotations

import enum
from typing import Optional

from sqlalchemy import Enum, Index, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class PluginState(str, enum.Enum):
    registered = "registered"
    disabled = "disabled"
    deprecated = "deprecated"


class PluginRegistry(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "plugin_registry"

    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    version: Mapped[str] = mapped_column(String(50), nullable=False, default="0.1.0")
    state: Mapped[PluginState] = mapped_column(
        Enum(PluginState, name="plugin_state"),
        default=PluginState.registered,
        nullable=False,
    )

    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    capabilities: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)


class DependencyGraph(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "dependency_graph"

    # Graph identity for traceability (e.g., "workflow-family:xyz@1.2.3").
    graph_key: Mapped[str] = mapped_column(String(256), nullable=False, unique=True)

    # Adjacency list / edges representation is stored in JSON for now.
    nodes: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    edges: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    provenance: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    __table_args__ = (Index("ix_dep_graph_key", "graph_key"),)

