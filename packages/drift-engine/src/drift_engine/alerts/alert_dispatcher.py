from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from ..models.drift_payloads import DriftReport


@dataclass(frozen=True)
class GovernanceAlert:
    title: str
    severity: str
    summary: Optional[str] = None
    metadata: dict[str, Any] | None = None


class AlertDispatcher:
    """
    Scaffold to translate drift reports into actionable governance alerts.
    """

    def to_alerts(self, report: DriftReport) -> list[GovernanceAlert]:
        if report.anomaly_count == 0:
            return []

        return [
            GovernanceAlert(
                title="Architectural drift detected",
                severity="warning",
                summary=f"{report.anomaly_count} anomalies detected",
                metadata={"anomalies": [a.model_dump(mode='json') for a in report.anomalies]},
            )
        ]

