from __future__ import annotations

import enum
from typing import List, Optional

from pydantic import BaseModel, Field


class DiffItemType(str, enum.Enum):
    file = "file"
    module = "module"
    dependency = "dependency"
    schema = "schema"
    model = "model"
    other = "other"


class DiffEntry(BaseModel):
    item_path: str
    item_type: DiffItemType = DiffItemType.other
    change_description: str


class DiffReport(BaseModel):
    added: List[DiffEntry] = Field(default_factory=list)
    removed: List[DiffEntry] = Field(default_factory=list)
    modified: List[DiffEntry] = Field(default_factory=list)

    @property
    def has_changes(self) -> bool:
        return bool(self.added or self.removed or self.modified)

