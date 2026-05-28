from __future__ import annotations

from typing import Any

from ..models.policy_definitions import (
    PolicyDefinition,
    PolicyScope,
    PolicySeverity,
    ValidationLogicType,
)
from ..reporting.compliance_report import PolicyViolation


class PluginBoundaryPolicy:
    definition = PolicyDefinition(
        rule_id="plugin_boundary_policy",
        name="Plugin boundary policy",
        severity=PolicySeverity.error,
        scope=PolicyScope.workflow,
        logic_type=ValidationLogicType.procedural,
        description="Ensures plugins are used only within allowed boundaries.",
    )

    def evaluate(self, *, payload: dict[str, Any]) -> list[PolicyViolation]:
        # Scaffold: real implementation would validate plugin boundary constraints.
        return []

