from __future__ import annotations

from typing import Any

from deepdiff import DeepDiff

from ..models.diff_payloads import DiffEntry, DiffItemType, DiffReport
from .base_differ import BaseDiffer


class SchemaDiffer(BaseDiffer):
    """
    Scaffold differ for comparing schema/model snapshots.

    Intended inputs (future):
    - SQLAlchemy model metadata snapshots
    - Alembic autogenerate output snapshots
    - Database schema state snapshots

    Constraint: does not connect to a DB or inspect real SQLAlchemy metadata yet.
    """

    def analyze_diff(self, before: Any, after: Any) -> DiffReport:
        dd = DeepDiff(before, after, ignore_order=True)
        if not dd:
            return DiffReport()

        # Scaffold mapping: represent any detected diff as a single "modified" entry.
        return DiffReport(
            modified=[
                DiffEntry(
                    item_path="schema_snapshot",
                    item_type=DiffItemType.schema,
                    change_description=f"Schema snapshot changed: {list(dd.keys())}",
                )
            ]
        )

