from __future__ import annotations

from kombu import Exchange, Queue


DEFAULT_EXCHANGE = Exchange("execution_engine", type="direct")

QUEUES = (
    Queue(
        "orchestration_queue",
        exchange=DEFAULT_EXCHANGE,
        routing_key="orchestration",
    ),
    Queue(
        "validation_queue",
        exchange=DEFAULT_EXCHANGE,
        routing_key="validation",
    ),
    Queue(
        "audit_queue",
        exchange=DEFAULT_EXCHANGE,
        routing_key="audit",
    ),
    Queue(
        "agent_execution_queue",
        exchange=DEFAULT_EXCHANGE,
        routing_key="agent_execution",
    ),
)

# Explicit routing prevents queue starvation and keeps workload isolation deterministic.
TASK_ROUTES = {
    "execution_engine.tasks.orchestration.*": {"queue": "orchestration_queue", "routing_key": "orchestration"},
    "execution_engine.tasks.validation.*": {"queue": "validation_queue", "routing_key": "validation"},
    "execution_engine.tasks.audit.*": {"queue": "audit_queue", "routing_key": "audit"},
    "execution_engine.tasks.agent_execution.*": {"queue": "agent_execution_queue", "routing_key": "agent_execution"},
}

