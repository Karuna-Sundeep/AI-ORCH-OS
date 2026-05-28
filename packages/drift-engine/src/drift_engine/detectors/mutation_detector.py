from __future__ import annotations

from typing import Any

from .base_detector import BaseDriftDetector
from ..models.drift_payloads import DriftAnomaly


class MutationDetector(BaseDriftDetector):
    def analyze(self, context_payload: Any) -> list[DriftAnomaly]:
        return []

