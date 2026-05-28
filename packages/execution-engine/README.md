# Execution Engine

`execution-engine` provides the queueing and worker primitives for running orchestration workloads asynchronously using **Celery** with **Redis**.

## Queue routing strategy

Workloads are explicitly routed into dedicated queues to avoid head-of-line blocking:

- **`orchestration_queue`**: high-level orchestration steps and coordination tasks
- **`validation_queue`**: validation and verification workloads
- **`audit_queue`**: audit trail generation and compliance checks
- **`agent_execution_queue`**: agent/tool execution workloads (no LLM integrations here)

## Local worker startup

From the repository root (or anywhere), set `REDIS_URL` and start workers that listen on specific queues:

```bash
set REDIS_URL=redis://localhost:6379/0
celery -A execution_engine.config.celery_app:celery_app worker -l INFO -Q orchestration_queue,validation_queue,audit_queue,agent_execution_queue
```

To run a worker for a single queue (example: validation):

```bash
set REDIS_URL=redis://localhost:6379/0
celery -A execution_engine.config.celery_app:celery_app worker -l INFO -Q validation_queue
```

This package intentionally contains **no** agent logic and does not wire into the FastAPI orchestrator yet.

