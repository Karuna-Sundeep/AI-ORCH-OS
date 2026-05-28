from __future__ import annotations

from datetime import datetime, timezone
from typing import List, Optional

from pydantic import BaseModel, Field


class RollbackRequest(BaseModel):
    target_milestone_id: str
    reason: str


class RecoveryLogEntry(BaseModel):
    at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    message: str


class RecoveryResult(BaseModel):
    status: str = Field(description="e.g. accepted/succeeded/failed (scaffold)")
    checkpoint_id: Optional[str] = None
    logs: List[RecoveryLogEntry] = Field(default_factory=list)

