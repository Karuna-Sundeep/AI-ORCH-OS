from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

from ..models.policy_definitions import PolicySeverity


class PolicyViolation(BaseModel):
    rule_id: str
    severity: PolicySeverity
    message: str
    evidence: Dict[str, Any] = Field(default_factory=dict)


class ComplianceReport(BaseModel):
    ok: bool
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    execution_id: Optional[str] = None
    scope: Optional[str] = None
    violations: List[PolicyViolation] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

