from __future__ import annotations

from typing import Any, Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from core.logger import bind_log_context, get_logger
from orchestrator_api.orchestration.graph_executor import GraphExecutor
from orchestrator_api.services.pipeline_orchestrator import PipelineOrchestrator


router = APIRouter(prefix="/tasks", tags=["execution"])
log = get_logger()

pipeline = PipelineOrchestrator()
graph = GraphExecutor()


class StartTaskResponse(BaseModel):
    task_id: str
    execution_id: str
    correlation_id: str
    status: str


class CallbackRequest(BaseModel):
    execution_id: str
    status: str = Field(description="executor/validator status string")
    governance_results: Optional[dict[str, Any]] = None


class CallbackResponse(BaseModel):
    task_id: str
    execution_id: str
    new_state: str


@router.post("/{task_id}/start", response_model=StartTaskResponse)
async def start_task(task_id: str) -> StartTaskResponse:
    cid = bind_log_context(task_id=task_id)
    res = await pipeline.start_task(task_id=task_id, correlation_id=cid)
    # initialize graph tracking for callbacks
    graph.init_execution(task_id=task_id, execution_id=res.execution_id, context_payload={"task_id": task_id})
    log.info("http_task_start", task_id=task_id, execution_id=res.execution_id)
    return StartTaskResponse(
        task_id=res.task_id,
        execution_id=res.execution_id,
        correlation_id=res.correlation_id,
        status=res.status,
    )


@router.post("/{task_id}/callback", response_model=CallbackResponse)
async def task_callback(task_id: str, payload: CallbackRequest) -> CallbackResponse:
    bind_log_context(task_id=task_id, execution_id=payload.execution_id)
    res = graph.on_callback(
        task_id=task_id,
        execution_id=payload.execution_id,
        status=payload.status,
        governance_results=payload.governance_results,
    )
    return CallbackResponse(
        task_id=res.task_id,
        execution_id=res.execution_id,
        new_state=res.new_state,
    )

