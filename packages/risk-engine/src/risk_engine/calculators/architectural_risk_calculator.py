from __future__ import annotations

from typing import Any

from ..models.risk_payloads import RiskScore
from .base_calculator import BaseRiskCalculator


class ArchitecturalRiskCalculator(BaseRiskCalculator):
    """
    Scaffold risk calculator intended to combine:
    - dependency depth / blast radius signals (dependency-engine)
    - schema drift signals (drift-engine schema_differ)

    Constraint: does not implement weighting formulas yet.
    """

    def calculate(self, context: Any) -> RiskScore:
        _ = context
        return RiskScore(score=0)

