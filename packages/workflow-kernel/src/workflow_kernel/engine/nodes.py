from __future__ import annotations

import logging
from datetime import datetime, timezone

from ..state.task_states import TaskState
from .types import OrchestrationState


log = logging.getLogger("workflow_kernel.langgraph")


def _stamp(history: list[str], label: str) -> list[str]:
    now = datetime.now(timezone.utc).isoformat()
    return [*history, f"{now}::{label}"]


def execute_task_node(state: OrchestrationState) -> OrchestrationState:
    log.info("execute_task_node", extra={"task_id": state["task_id"], "state": state["current_state"]})
    history = _stamp(state["history"], "execute_task_node")
    return {
        **state,
        "current_state": TaskState.IN_PROGRESS.value,
        "history": history,
    }


def validate_task_node(state: OrchestrationState) -> OrchestrationState:
    log.info("validate_task_node", extra={"task_id": state["task_id"], "state": state["current_state"]})
    history = _stamp(state["history"], "validate_task_node")
    return {
        **state,
        "current_state": TaskState.VALIDATING.value,
        "history": history,
    }


def audit_task_node(state: OrchestrationState) -> OrchestrationState:
    log.info("audit_task_node", extra={"task_id": state["task_id"], "state": state["current_state"]})
    history = _stamp(state["history"], "audit_task_node")

    # Deterministic placeholder: if governance_results says audit_required, keep it.
    gov = state.get("governance_results", {})
    if "audit_required" not in gov:
        gov = {**gov, "audit_required": False}

    return {
        **state,
        "current_state": TaskState.AUDIT_REQUIRED.value if gov.get("audit_required") else TaskState.COMPLETE.value,
        "governance_results": gov,
        "history": history,
    }


def complete_task_node(state: OrchestrationState) -> OrchestrationState:
    log.info("complete_task_node", extra={"task_id": state["task_id"], "state": state["current_state"]})
    history = _stamp(state["history"], "complete_task_node")
    return {
        **state,
        "current_state": TaskState.COMPLETE.value,
        "history": history,
    }


def rollback_node(state: OrchestrationState) -> OrchestrationState:
    """
    Deterministic placeholder rollback node.

    Real rollback will be implemented via recovery interfaces and checkpoint store.
    """

    log.info("rollback_node", extra={"task_id": state["task_id"], "state": state["current_state"]})
    history = _stamp(state["history"], "rollback_node")
    return {
        **state,
        "current_state": "ROLLBACK",
        "history": history,
    }

