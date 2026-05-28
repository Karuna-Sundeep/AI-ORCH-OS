from __future__ import annotations

from typing import Any, Protocol

from ..models.audit_reports import AuditFinding


class BaseAuditor(Protocol):
    def audit(self, context_payload: Any) -> list[AuditFinding]:
        """Audit the given context payload and return a list of findings."""

