from __future__ import annotations

from typing import Any

from ..models.policy_definitions import (
    PolicyDefinition,
    PolicyScope,
    PolicySeverity,
    ValidationLogicType,
)
from ..reporting.compliance_report import PolicyViolation


class UIContractPolicy:
    definition = PolicyDefinition(
        rule_id="ui_contract_policy",
        name="Frozen UI contract policy",
        severity=PolicySeverity.critical,
        scope=PolicyScope.task,
        logic_type=ValidationLogicType.procedural,
        description="Ensures frozen UI contracts are not violated.",
    )

    def evaluate(self, *, payload: dict[str, Any]) -> list[PolicyViolation]:
        # Scaffold: real implementation would compare against frozen contracts.
        return []

