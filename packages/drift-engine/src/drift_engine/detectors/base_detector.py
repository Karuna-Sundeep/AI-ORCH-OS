from __future__ import annotations

from typing import Any, Protocol

from ..models.drift_payloads import DriftAnomaly


class BaseDriftDetector(Protocol):
    def analyze(self, context_payload: Any) -> list[DriftAnomaly]:
        """Analyze the given payload and return detected drift anomalies."""

