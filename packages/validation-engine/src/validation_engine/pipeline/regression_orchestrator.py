from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Tuple

from ..core.base_validator import BaseValidator, PostExecutionPayload
from ..reports.validation_report import ValidationReport
from .pipeline_models import RegressionConfig, RegressionResult, ValidationReportSummary
from .registry import ValidatorRegistry


@dataclass
class RegressionOrchestrator:
    """
    Orchestrates a deterministic suite of validators after an execution finishes.
    """

    registry: ValidatorRegistry = field(default_factory=ValidatorRegistry)

    def run(
        self,
        *,
        payload: PostExecutionPayload,
        config: RegressionConfig,
    ) -> RegressionResult:
        suite: List[Tuple[str, BaseValidator]] = self.registry.load(config)

        summaries: list[ValidationReportSummary] = []
        all_passed = True

        for name, validator in suite:
            report: ValidationReport = validator.validate(payload)
            summaries.append(
                ValidationReportSummary(
                    validator=name,
                    passed=report.passed,
                    issue_count=len(report.issues),
                )
            )
            if not report.passed:
                all_passed = False

        return RegressionResult(passed=all_passed, summaries=summaries)

