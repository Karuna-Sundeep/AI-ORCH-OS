from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from ..models.audit_reports import AuditReport


Decision = Literal["allow", "human_approval_required", "auto_rollback_required"]


@dataclass(frozen=True)
class RiskCalculator:
    """
    Scaffolded risk evaluator for audit reports.
    """

    human_approval_threshold: int = 6
    auto_rollback_threshold: int = 9

    def decide(self, report: AuditReport) -> Decision:
        max_sev = report.max_severity
        if max_sev >= self.auto_rollback_threshold:
            return "auto_rollback_required"
        if max_sev >= self.human_approval_threshold:
            return "human_approval_required"
        return "allow"

