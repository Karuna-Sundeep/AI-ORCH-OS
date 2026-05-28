from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional


@dataclass(frozen=True)
class ValidationHandoffPayload:
    """
    Payload prepared for downstream validation services (e.g., gemini-validator).
    """

    execution_id: Optional[str]
    session_id: str
    implementation_summary: Dict[str, Any]
    context: Dict[str, Any]


class ValidationHandoffPreparer:
    """
    Scaffold for preparing validation payloads from execution artifacts.
    """

    def prepare(
        self,
        *,
        session_id: str,
        execution_id: Optional[str],
        implementation_summary: Dict[str, Any],
        context: Dict[str, Any],
    ) -> ValidationHandoffPayload:
        return ValidationHandoffPayload(
            execution_id=execution_id,
            session_id=session_id,
            implementation_summary=implementation_summary,
            context=context,
        )

