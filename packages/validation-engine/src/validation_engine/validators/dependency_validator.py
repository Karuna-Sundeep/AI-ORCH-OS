from __future__ import annotations

from typing import Any

from ..core.base_validator import BaseValidator
from ..reports.validation_report import ValidationReport


class DependencyValidator(BaseValidator):
    """
    Scaffold validator for restricted imports/dependencies.

    Constraint: does not scan files or parse AST yet.
    """

    def validate(self, payload: Any) -> ValidationReport:
        return ValidationReport()

