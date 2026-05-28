from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..models.drift_payloads import DriftReport


@dataclass(frozen=True)
class DriftRemediator:
    """
    Scaffold for generating fix recommendations from drift anomalies.

    Constraint: no code modifications, no LLM calls.
    """

    def recommend(self, report: DriftReport) -> list[dict[str, Any]]:
        if report.anomaly_count == 0:
            return []
        return [
            {
                "title": "Investigate drift anomalies and align with architecture constraints",
                "anomaly_count": report.anomaly_count,
            }
        ]

