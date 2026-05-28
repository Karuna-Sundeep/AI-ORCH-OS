from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from core.logger import bind_log_context, get_logger

from workflow_kernel.engine import GraphFactory, OrchestrationState


@dataclass(frozen=True)
class CallbackResult:
    task_id: str
    execution_id: str
    new_state: str


class GraphExecutor:
    """
    Wraps workflow-kernel LangGraph orchestration.

    This class is responsible for advancing the graph based on status callbacks
    from executor/validator systems (placeholder integration).
    """

    def __init__(self) -> None:
        self._log = get_logger()
        self._graph = GraphFactory().build().compile()
        self._state_by_execution: dict[str, OrchestrationState] = {}

    def init_execution(self, *, task_id: str, execution_id: str, context_payload: dict[str, Any]) -> None:
        bind_log_context(task_id=task_id, execution_id=execution_id)
        self._state_by_execution[execution_id] = {
            "task_id": task_id,
            "current_state": "READY",
            "history": [],
            "context_payload": context_payload,
            "governance_results": {},
        }
        self._log.info("graph_init", task_id=task_id, execution_id=execution_id)

    def on_callback(
        self,
        *,
        task_id: str,
        execution_id: str,
        status: str,
        governance_results: Optional[dict[str, Any]] = None,
    ) -> CallbackResult:
        bind_log_context(task_id=task_id, execution_id=execution_id)

        state = self._state_by_execution.get(execution_id)
        if state is None:
            state = {
                "task_id": task_id,
                "current_state": "READY",
                "history": [],
                "context_payload": {},
                "governance_results": {},
            }

        if governance_results:
            state = {**state, "governance_results": {**state["governance_results"], **governance_results}}

        # Deterministic placeholder: invoke once to advance.
        new_state: OrchestrationState = self._graph.invoke(state)  # type: ignore[assignment]
        self._state_by_execution[execution_id] = new_state

        self._log.info("graph_advanced", status=status, new_state=new_state["current_state"])

        return CallbackResult(
            task_id=task_id,
            execution_id=execution_id,
            new_state=new_state["current_state"],
        )

