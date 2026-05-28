from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable, List, Optional

from ..policies.base_policy import BasePolicy
from ..reporting.compliance_report import ComplianceReport, PolicyViolation
from ..logging import get_logger


@dataclass
class GovernanceEngine:
    """
    Deterministic policy evaluation engine.

    Loads policies (provided by the caller) and evaluates them in stable order.
    """

    policies: List[BasePolicy] = field(default_factory=list)

    def evaluate(
        self,
        *,
        payload: dict[str, Any],
        execution_id: Optional[str] = None,
        scope: Optional[str] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> ComplianceReport:
        log = get_logger(__name__)
        log.info("governance_evaluate_start")
        violations: list[PolicyViolation] = []

        for policy in self.policies:
            res = policy.evaluate(payload=payload)
            # Stable accumulation.
            violations.extend(res)

        ok = len(violations) == 0
        log.info("governance_evaluate_end", extra={"ok": ok, "violations": len(violations)})
        return ComplianceReport(
            ok=ok,
            execution_id=execution_id,
            scope=scope,
            violations=violations,
            metadata=metadata or {},
        )

    def register(self, policy: BasePolicy) -> None:
        self.policies.append(policy)

