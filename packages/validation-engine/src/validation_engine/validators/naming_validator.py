from __future__ import annotations

from typing import Any

from ..core.base_validator import BaseValidator
from ..reports.validation_report import ValidationReport


class NamingValidator(BaseValidator):
    """
    Scaffold validator for deterministic naming conventions.

    Constraint: does not implement regex parsing yet.
    """

    def validate(self, payload: Any) -> ValidationReport:
        return ValidationReport()

