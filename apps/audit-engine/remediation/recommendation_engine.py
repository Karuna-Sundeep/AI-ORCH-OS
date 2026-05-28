from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..models.audit_reports import AuditFinding


@dataclass(frozen=True)
class RecommendationEngine:
    """
    Scaffold for generating structured fix recommendations for critical findings.

    Constraint: no external calls or code modifications yet.
    """

    def recommend(self, findings: list[AuditFinding]) -> list[dict[str, Any]]:
        # Placeholder: future implementation will generate deterministic instructions.
        return [
            {
                "title": "Review critical findings and propose fixes",
                "finding_count": len(findings),
            }
        ]

