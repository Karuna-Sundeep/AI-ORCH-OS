from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True)
class DriftReport:
    drift_detected: bool
    summary: Optional[str] = None
    details: dict[str, Any] | None = None


class DriftAnalyzer:
    """
    Detects architectural drift between expected constraints and observed changes.

    Scaffold: does not implement diffing/semantic drift detection yet.
    """

    def analyze(self, *, expected_architecture: dict[str, Any], observed_changes: dict[str, Any]) -> DriftReport:
        return DriftReport(drift_detected=False, summary=None, details={})

