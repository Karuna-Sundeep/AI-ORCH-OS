from __future__ import annotations

from typing import Any

from ..models.policy_definitions import (
    PolicyDefinition,
    PolicyScope,
    PolicySeverity,
    ValidationLogicType,
)
from ..reporting.compliance_report import PolicyViolation


class DependencyPolicy:
    definition = PolicyDefinition(
        rule_id="dependency_policy",
        name="Dependency policy",
        severity=PolicySeverity.error,
        scope=PolicyScope.repository,
        logic_type=ValidationLogicType.procedural,
        description="Ensures dependency constraints are not violated.",
    )

    def evaluate(self, *, payload: dict[str, Any]) -> list[PolicyViolation]:
        # Scaffold: real implementation would enforce dependency allow/deny lists.
        return []

