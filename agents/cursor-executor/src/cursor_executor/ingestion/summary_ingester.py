from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class FileChange(BaseModel):
    path: str
    change_type: str = Field(description="e.g., add/update/delete")


class CursorImplementationSummary(BaseModel):
    """
    Structured summary returned by the executor environment.

    This is a schema scaffold; exact fields may evolve as the integration hardens.
    """

    session_id: str
    execution_id: Optional[str] = None
    status: str = Field(description="executor-level status, e.g. succeeded/failed")
    files_changed: List[FileChange] = Field(default_factory=list)
    notes: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class SummaryIngester:
    """
    Parses and validates structured summaries returned by Cursor.
    """

    def parse(self, payload: dict[str, Any]) -> CursorImplementationSummary:
        return CursorImplementationSummary.model_validate(payload)

