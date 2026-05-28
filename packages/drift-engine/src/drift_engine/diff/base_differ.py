from __future__ import annotations

from typing import Any, Protocol

from ..models.diff_payloads import DiffReport


class BaseDiffer(Protocol):
    def analyze_diff(self, before: Any, after: Any) -> DiffReport:
        """Return a structured DiffReport comparing before vs after."""

