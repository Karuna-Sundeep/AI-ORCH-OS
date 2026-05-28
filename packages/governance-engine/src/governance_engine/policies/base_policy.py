from __future__ import annotations

from typing import Any, Protocol

from ..models.policy_definitions import PolicyDefinition
from ..reporting.compliance_report import PolicyViolation


class BasePolicy(Protocol):
    definition: PolicyDefinition

    def evaluate(self, *, payload: dict[str, Any]) -> list[PolicyViolation]:
        """
        Evaluate this policy against an execution payload.

        Implementations must be deterministic: the same payload yields the same
        violations in stable order.
        """

