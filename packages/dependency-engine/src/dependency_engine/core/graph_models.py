from __future__ import annotations

import enum
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class GraphNodeType(str, enum.Enum):
    workflow = "workflow"
    plugin = "plugin"
    contract = "contract"
    schema = "schema"
    module = "module"


class GraphRelationshipType(str, enum.Enum):
    depends_on = "depends_on"
    implements = "implements"
    modifies = "modifies"


class GraphNode(BaseModel):
    node_id: str = Field(description="Stable unique node identifier.")
    node_type: GraphNodeType
    label: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class GraphEdge(BaseModel):
    from_node_id: str
    to_node_id: str
    relationship_type: GraphRelationshipType
    metadata: Dict[str, Any] = Field(default_factory=dict)

