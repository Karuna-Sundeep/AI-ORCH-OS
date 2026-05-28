from __future__ import annotations

from langgraph.graph import END, StateGraph

from ..state.task_states import TaskState
from .nodes import (
    audit_task_node,
    complete_task_node,
    execute_task_node,
    rollback_node,
    validate_task_node,
)
from .types import OrchestrationState


class GraphFactory:
    """
    Builds a LangGraph StateGraph mirroring deterministic TaskState transitions.
    """

    def build(self) -> StateGraph[OrchestrationState]:
        graph = StateGraph(OrchestrationState)

        # Nodes are placeholder functions; they log and update OrchestrationState.
        graph.add_node(TaskState.READY.value, execute_task_node)
        graph.add_node(TaskState.IN_PROGRESS.value, validate_task_node)
        graph.add_node(TaskState.VALIDATING.value, audit_task_node)
        graph.add_node(TaskState.AUDIT_REQUIRED.value, execute_task_node)  # remediation loop
        graph.add_node(TaskState.COMPLETE.value, complete_task_node)
        graph.add_node("ROLLBACK", rollback_node)

        graph.set_entry_point(TaskState.READY.value)

        # Required edges:
        graph.add_edge(TaskState.READY.value, TaskState.IN_PROGRESS.value)
        graph.add_edge(TaskState.IN_PROGRESS.value, TaskState.VALIDATING.value)

        # VALIDATING -> COMPLETE OR AUDIT_REQUIRED OR ROLLBACK:
        graph.add_conditional_edges(
            TaskState.VALIDATING.value,
            lambda s: "ROLLBACK"
            if s.get("governance_results", {}).get("audit_violation")
            or s.get("governance_results", {}).get("critical_failure")
            else (
                TaskState.AUDIT_REQUIRED.value
                if s.get("governance_results", {}).get("audit_required")
                else TaskState.COMPLETE.value
            ),
            {
                TaskState.COMPLETE.value: TaskState.COMPLETE.value,
                TaskState.AUDIT_REQUIRED.value: TaskState.AUDIT_REQUIRED.value,
                "ROLLBACK": "ROLLBACK",
            },
        )

        # AUDIT_REQUIRED -> IN_PROGRESS (on remediation)
        graph.add_edge(TaskState.AUDIT_REQUIRED.value, TaskState.IN_PROGRESS.value)

        # COMPLETE ends.
        graph.add_edge(TaskState.COMPLETE.value, END)

        # Rollback ends (for now).
        graph.add_edge("ROLLBACK", END)

        return graph

