from __future__ import annotations

from typing import Any

from ..core.base_validator import BaseValidator
from ..reports.validation_report import ValidationReport


class ContractValidator(BaseValidator):
    """
    Scaffold validator for interface/API contract checks.

    Constraint: does not scan files or parse schemas yet.
    """

    def validate(self, payload: Any) -> ValidationReport:
        return ValidationReport()

