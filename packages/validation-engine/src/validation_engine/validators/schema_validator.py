from __future__ import annotations

from typing import Any

from ..core.base_validator import BaseValidator
from ..reports.validation_report import ValidationReport


class SchemaValidator(BaseValidator):
    """
    Scaffold validator for validating data structures.

    Constraint: does not implement JSON Schema validation yet.
    """

    def validate(self, payload: Any) -> ValidationReport:
        return ValidationReport()

