from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass(frozen=True)
class RemediationTask:
    """
    Deterministic remediation task representation.
    """

    title: str
    kind: str  # "rollback" | "fix" (kept as str for now)
    rationale: str
    inputs: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RemediationPlan:
    ok: bool
    tasks: list[RemediationTask] = field(default_factory=list)
    summary: Optional[str] = None


class TaskGenerator:
    """
    Formulates rollback/fix tasks when validation fails.

    This is deterministic scaffolding logic, not an AI planner.
    """

    def generate(
        self,
        *,
        validation_ok: bool,
        failure_reason: Optional[str] = None,
        context: Optional[dict[str, Any]] = None,
    ) -> RemediationPlan:
        if validation_ok:
            return RemediationPlan(ok=True, tasks=[], summary="No remediation required.")

        reason = failure_reason or "Validation failed."
        ctx = context or {}

        # Deterministic default: propose a fix task first, rollback as a fallback.
        tasks = [
            RemediationTask(
                title="Generate fix task to address validation failures",
                kind="fix",
                rationale=reason,
                inputs={"context_keys": sorted(ctx.keys())},
            ),
            RemediationTask(
                title="Prepare rollback task if fix is not feasible",
                kind="rollback",
                rationale=reason,
                inputs={"context_keys": sorted(ctx.keys())},
            ),
        ]

        return RemediationPlan(ok=False, tasks=tasks, summary=reason)

