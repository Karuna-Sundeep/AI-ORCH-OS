from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field


class DriftAnomaly(BaseModel):
    anomaly_type: str
    description: str
    confidence_score: float = Field(ge=0.0, le=1.0)


class DriftReport(BaseModel):
    anomalies: List[DriftAnomaly] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)

    @property
    def anomaly_count(self) -> int:
        return len(self.anomalies)

