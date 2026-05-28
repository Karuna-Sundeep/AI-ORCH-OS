from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Any, Optional

from core.logger import bind_log_context, get_logger

from prompt_engine import ContextPayload, TemplatePromptCompiler


@dataclass(frozen=True)
class PipelineStartResult:
    task_id: str
    execution_id: str
    correlation_id: str
    status: str


class PipelineOrchestrator:
    """
    Orchestration entrypoint for kicking off a task execution.

    Responsibilities (scaffolded):
    - Request context payload from context-engine (placeholder)
    - Compile prompt using prompt-engine (deterministic)
    - Dispatch work to execution-engine (Celery queue) (placeholder)
    """

    def __init__(self) -> None:
        self._compiler = TemplatePromptCompiler()
        self._log = get_logger()

    async def start_task(self, *, task_id: str, correlation_id: Optional[str] = None) -> PipelineStartResult:
        cid = bind_log_context(
            correlation_id=correlation_id,
            task_id=task_id,
        )

        execution_id = f"exec_{uuid.uuid4().hex[:12]}"
        bind_log_context(execution_id=execution_id)

        self._log.info("pipeline_start", task_id=task_id, execution_id=execution_id)

        context_payload = await self._get_context_payload(task_id=task_id)

        prompt = self._compile_prompt(
            task_id=task_id,
            context_payload=context_payload,
        )

        await self._dispatch_to_execution_engine(
            task_id=task_id,
            execution_id=execution_id,
            prompt=prompt,
            context_payload=context_payload,
            correlation_id=cid,
        )

        self._log.info("pipeline_dispatched", task_id=task_id, execution_id=execution_id)

        return PipelineStartResult(
            task_id=task_id,
            execution_id=execution_id,
            correlation_id=cid,
            status="dispatched",
        )

    async def _get_context_payload(self, *, task_id: str) -> dict[str, Any]:
        # Placeholder boundary: context-engine integration comes later.
        self._log.info("context_engine_request", task_id=task_id)
        return {"task_id": task_id, "context_version": "scaffold"}

    def _compile_prompt(self, *, task_id: str, context_payload: dict[str, Any]) -> str:
        payload = ContextPayload(
            user_input=f"Execute task_id={task_id} deterministically.",
            execution_history={"execution_id": None, "events": []},
        )
        # Attach context as a stable metadata slice.
        payload = payload.model_copy(
            update={
                "architecture": {"invariants": [], "non_goals": [], "tech_stack": {}},
            }
        )
        prompt = self._compiler.compile(payload)
        self._log.info("prompt_compiled", task_id=task_id, prompt_len=len(prompt))
        return prompt

    async def _dispatch_to_execution_engine(
        self,
        *,
        task_id: str,
        execution_id: str,
        prompt: str,
        context_payload: dict[str, Any],
        correlation_id: str,
    ) -> None:
        # Placeholder boundary: execution-engine Celery dispatch comes later.
        self._log.info(
            "execution_engine_dispatch_request",
            task_id=task_id,
            execution_id=execution_id,
            correlation_id=correlation_id,
            queue="agent_execution_queue",
        )
        _ = (prompt, context_payload)

