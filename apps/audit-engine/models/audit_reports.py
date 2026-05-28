from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import BaseModel, Field


HealthStatus = Literal["healthy", "degraded", "critical"]


class AuditFinding(BaseModel):
    finding_type: str
    description: str
    severity_score: int = Field(ge=1, le=10)


class AuditReport(BaseModel):
    findings: List[AuditFinding] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)

    @property
    def max_severity(self) -> int:
        return max((f.severity_score for f in self.findings), default=0)

    @property
    def health_status(self) -> HealthStatus:
        if self.max_severity >= 8:
            return "critical"
        if self.max_severity >= 4:
            return "degraded"
        return "healthy"

