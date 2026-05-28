from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True)
class GovernanceValidationResult:
    ok: bool
    reason: Optional[str] = None
    violations: list[str] | None = None
    details: dict[str, Any] | None = None


class GovernanceValidator:
    """
    Ensures frozen UI contracts or dependency constraints are not violated.

    Scaffold: does not evaluate real policy/contract formats yet.
    """

    def validate(
        self,
        *,
        execution_summary: dict[str, Any],
        frozen_ui_contracts: dict[str, Any],
        dependency_constraints: dict[str, Any],
    ) -> GovernanceValidationResult:
        return GovernanceValidationResult(ok=True, reason=None, violations=[], details={})

