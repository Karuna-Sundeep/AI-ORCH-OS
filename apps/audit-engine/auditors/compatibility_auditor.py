from __future__ import annotations

from typing import Any

from .base_auditor import BaseAuditor
from ..models.audit_reports import AuditFinding


class CompatibilityAuditor(BaseAuditor):
    def audit(self, context_payload: Any) -> list[AuditFinding]:
        return []

