from __future__ import annotations

import enum
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class PolicySeverity(str, enum.Enum):
    info = "info"
    warning = "warning"
    error = "error"
    critical = "critical"


class PolicyScope(str, enum.Enum):
    task = "task"
    workflow = "workflow"
    repository = "repository"
    release = "release"


class ValidationLogicType(str, enum.Enum):
    declarative = "declarative"
    procedural = "procedural"
    external_attestation = "external_attestation"


class PolicyDefinition(BaseModel):
    rule_id: str = Field(description="Stable unique identifier for this policy rule.")
    name: str
    severity: PolicySeverity = PolicySeverity.error
    scope: PolicyScope = PolicyScope.task
    logic_type: ValidationLogicType = ValidationLogicType.procedural

    description: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

