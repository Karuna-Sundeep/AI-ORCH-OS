from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from ..analyzers.drift_analyzer import DriftAnalyzer, DriftReport
from ..analyzers.task_analyzer import TaskAnalyzer, TaskReadiness
from ..enhancers.prompt_enhancer import PromptEnhancer, EnhancedPrompt
from ..remediation.task_generator import RemediationPlan, TaskGenerator
from ..validators.execution_validator import ExecutionValidator, ExecutionValidationResult
from ..validators.governance_validator import GovernanceValidator, GovernanceValidationResult


@dataclass(frozen=True)
class ReviewResult:
    ok: bool
    drift: DriftReport
    readiness: TaskReadiness
    execution_validation: ExecutionValidationResult
    governance_validation: GovernanceValidationResult
    remediation: RemediationPlan
    remediation_prompt: Optional[EnhancedPrompt] = None


class ReviewPipeline:
    """
    Deterministic review flow:
    analyze -> validate -> (optional) generate remediation artifacts.

    Scaffold: no provider calls, no persistence, no external wiring.
    """

    def __init__(
        self,
        *,
        drift_analyzer: DriftAnalyzer | None = None,
        task_analyzer: TaskAnalyzer | None = None,
        execution_validator: ExecutionValidator | None = None,
        governance_validator: GovernanceValidator | None = None,
        task_generator: TaskGenerator | None = None,
        prompt_enhancer: PromptEnhancer | None = None,
    ) -> None:
        self._drift = drift_analyzer or DriftAnalyzer()
        self._task = task_analyzer or TaskAnalyzer()
        self._exec_val = execution_validator or ExecutionValidator()
        self._gov_val = governance_validator or GovernanceValidator()
        self._tasks = task_generator or TaskGenerator()
        self._enhancer = prompt_enhancer or PromptEnhancer()

    def run(
        self,
        *,
        expected_architecture: dict[str, Any],
        observed_changes: dict[str, Any],
        task: dict[str, Any],
        context: dict[str, Any],
        execution_summary: dict[str, Any],
        task_constraints: dict[str, Any],
        frozen_ui_contracts: dict[str, Any],
        dependency_constraints: dict[str, Any],
    ) -> ReviewResult:
        drift = self._drift.analyze(
            expected_architecture=expected_architecture,
            observed_changes=observed_changes,
        )
        readiness = self._task.analyze(task=task, context=context)

        exec_res = self._exec_val.validate(
            execution_summary=execution_summary,
            task_constraints=task_constraints,
        )
        gov_res = self._gov_val.validate(
            execution_summary=execution_summary,
            frozen_ui_contracts=frozen_ui_contracts,
            dependency_constraints=dependency_constraints,
        )

        ok = bool(readiness.ready and exec_res.ok and gov_res.ok and not drift.drift_detected)
        remediation = self._tasks.generate(
            validation_ok=ok,
            failure_reason=(
                drift.summary
                or exec_res.reason
                or gov_res.reason
                or (None if ok else "Review failed.")
            ),
            context=context,
        )

        remediation_prompt: Optional[EnhancedPrompt] = None
        if not ok:
            remediation_prompt = self._enhancer.enhance(
                base_system="You are a deterministic remediation planner.",
                base_user=remediation.summary or "Generate remediation steps.",
                context=context,
            )

        return ReviewResult(
            ok=ok,
            drift=drift,
            readiness=readiness,
            execution_validation=exec_res,
            governance_validation=gov_res,
            remediation=remediation,
            remediation_prompt=remediation_prompt,
        )

