from __future__ import annotations

import enum
from dataclasses import dataclass

from ..models.risk_payloads import RiskScore


class RiskGateDecision(str, enum.Enum):
    allow = "ALLOW"
    audit_required = "AUDIT_REQUIRED"
    manual_approval = "MANUAL_APPROVAL"


@dataclass(frozen=True)
class RiskThresholdPolicy:
    """
    Threshold policy mapping scores into governance actions.
    """

    audit_required_at: int = 60
    manual_approval_at: int = 85

    def decide(self, risk: RiskScore) -> RiskGateDecision:
        if risk.score >= self.manual_approval_at:
            return RiskGateDecision.manual_approval
        if risk.score >= self.audit_required_at:
            return RiskGateDecision.audit_required
        return RiskGateDecision.allow

