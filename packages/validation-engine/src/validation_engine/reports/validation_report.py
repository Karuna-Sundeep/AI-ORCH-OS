from __future__ import annotations

import enum
from typing import List, Optional

from pydantic import BaseModel, Field


class ValidationSeverity(str, enum.Enum):
    info = "info"
    warning = "warning"
    error = "error"


class ValidationIssue(BaseModel):
    code: str
    description: str
    severity: ValidationSeverity = ValidationSeverity.error


class ValidationReport(BaseModel):
    issues: List[ValidationIssue] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)

    @property
    def passed(self) -> bool:
        return all(issue.severity != ValidationSeverity.error for issue in self.issues)

    @property
    def failed(self) -> bool:
        return not self.passed

    def add(self, issue: ValidationIssue) -> None:
        self.issues.append(issue)

