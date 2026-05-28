from __future__ import annotations

from typing import Any, Protocol

from ..models.risk_payloads import RiskScore


class BaseRiskCalculator(Protocol):
    def calculate(self, context: Any) -> RiskScore:
        """Calculate a RiskScore from the given context."""

