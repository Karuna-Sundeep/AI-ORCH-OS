from __future__ import annotations

from typing import Any, List, Optional

from pydantic import BaseModel, Field


class RiskScore(BaseModel):
    score: int = Field(ge=0, le=100)


class RiskFactor(BaseModel):
    factor_name: str
    impact_weight: float = Field(ge=0.0)
    score_contribution: float = Field(ge=0.0)
    details: dict[str, Any] = Field(default_factory=dict)


class RiskReport(BaseModel):
    risk: RiskScore
    factors: List[RiskFactor] = Field(default_factory=list)
    reasoning: Optional[str] = None
    metadata: dict[str, Any] = Field(default_factory=dict)

