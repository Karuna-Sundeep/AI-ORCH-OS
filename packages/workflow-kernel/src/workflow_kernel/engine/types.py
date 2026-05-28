from __future__ import annotations

from typing import Any, List, TypedDict


class OrchestrationState(TypedDict):
    task_id: str
    current_state: str
    history: List[str]
    context_payload: dict[str, Any]
    governance_results: dict[str, Any]

