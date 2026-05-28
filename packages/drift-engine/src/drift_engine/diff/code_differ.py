from __future__ import annotations

from typing import Any

from deepdiff import DeepDiff

from ..models.diff_payloads import DiffEntry, DiffItemType, DiffReport
from .base_differ import BaseDiffer


class CodeDiffer(BaseDiffer):
    """
    Scaffold differ for structural code changes.

    Intended inputs (future):
    - File manifest snapshots (paths + hashes + types)
    - Dependency graph snapshots (imports/deps)
    - Module boundary declarations

    Constraint: does not scan the filesystem or parse code yet.
    """

    def analyze_diff(self, before: Any, after: Any) -> DiffReport:
        dd = DeepDiff(before, after, ignore_order=True)
        if not dd:
            return DiffReport()

        return DiffReport(
            modified=[
                DiffEntry(
                    item_path="code_structure_snapshot",
                    item_type=DiffItemType.module,
                    change_description=f"Structural snapshot changed: {list(dd.keys())}",
                )
            ]
        )

