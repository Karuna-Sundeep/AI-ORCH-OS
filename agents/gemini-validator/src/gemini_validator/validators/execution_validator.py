from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True)
class ExecutionValidationResult:
    ok: bool
    reason: Optional[str] = None
    details: dict[str, Any] | None = None


class ExecutionValidator:
    """
    Validates an execution summary against task constraints.

    Scaffold: does not parse/interpret domain-specific execution structures yet.
    """

    def validate(self, *, execution_summary: dict[str, Any], task_constraints: dict[str, Any]) -> ExecutionValidationResult:
        # Placeholder: future implementation will compare fields deterministically.
        return ExecutionValidationResult(ok=True, reason=None, details={})

