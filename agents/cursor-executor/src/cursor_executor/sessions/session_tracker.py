from __future__ import annotations

import enum
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Optional


class SessionState(str, enum.Enum):
    started = "started"
    paused = "paused"
    stopped = "stopped"


@dataclass
class SessionRecord:
    session_id: str
    state: SessionState = SessionState.started
    started_at: datetime = datetime.now(timezone.utc)
    last_updated_at: datetime = datetime.now(timezone.utc)


class SessionTracker:
    """
    Scaffolded in-memory session tracker.

    Constraint: no external persistence or Cursor session APIs yet.
    """

    def __init__(self) -> None:
        self._sessions: Dict[str, SessionRecord] = {}

    def start(self, session_id: str) -> SessionRecord:
        now = datetime.now(timezone.utc)
        rec = SessionRecord(
            session_id=session_id,
            state=SessionState.started,
            started_at=now,
            last_updated_at=now,
        )
        self._sessions[session_id] = rec
        return rec

    def pause(self, session_id: str) -> SessionRecord:
        rec = self._require(session_id)
        rec.state = SessionState.paused
        rec.last_updated_at = datetime.now(timezone.utc)
        return rec

    def resume(self, session_id: str) -> SessionRecord:
        rec = self._require(session_id)
        rec.state = SessionState.started
        rec.last_updated_at = datetime.now(timezone.utc)
        return rec

    def stop(self, session_id: str) -> SessionRecord:
        rec = self._require(session_id)
        rec.state = SessionState.stopped
        rec.last_updated_at = datetime.now(timezone.utc)
        return rec

    def get(self, session_id: str) -> Optional[SessionRecord]:
        return self._sessions.get(session_id)

    def _require(self, session_id: str) -> SessionRecord:
        rec = self._sessions.get(session_id)
        if rec is None:
            raise KeyError(f"Unknown session_id: {session_id}")
        return rec

