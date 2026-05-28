from __future__ import annotations

from datetime import datetime, timezone
from typing import List, Optional

from pydantic import BaseModel, Field


class RegressionConfig(BaseModel):
    enabled_validators: List[str] = Field(
        default_factory=list,
        description="Validator type names to run in deterministic sequence.",
    )


class ValidationReportSummary(BaseModel):
    validator: str
    passed: bool
    issue_count: int


class RegressionResult(BaseModel):
    passed: bool
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    summaries: List[ValidationReportSummary] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)

