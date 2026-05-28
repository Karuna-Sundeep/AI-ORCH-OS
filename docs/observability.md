## Observability (Local Structured Logging)

This monorepo uses **structured JSON logs** with a consistent schema to make execution traces searchable and correlation-friendly, without depending on third‑party SaaS tools yet.

### Standard log fields

All services should emit JSON objects with these common fields:

- **`timestamp`**: ISO-8601 UTC time (e.g. `2026-05-28T10:30:00+00:00`)
- **`severity`**: log level (`DEBUG`/`INFO`/`WARNING`/`ERROR`)
- **`event_type`**: stable event identifier (e.g. `celery_task_prerun`)
- **`correlation_id`**: end-to-end request/workflow correlation key
- **`execution_id`**: workflow/task execution identifier (when applicable)
- **`task_id`**: Celery task id or internal task identifier (when applicable)
- **`agent_name`**: agent origin identifier (when applicable)
- **`agent_origin`**: subsystem origin (`dashboard`, `orchestrator-api`, `execution-engine`, `audit-engine`, etc.)

Service-specific fields may be added, but the above should remain stable.

### Correlation strategy

#### HTTP services

- The UI or caller should send `X-Correlation-Id`.
- Services propagate `X-Correlation-Id` in responses and logs.

Implemented:
- **`apps/orchestrator-api`**: middleware binds correlation id into `structlog` contextvars.
- **`apps/audit-engine`**: middleware binds correlation id into `structlog` contextvars.

#### Celery workers

- Correlation should be passed via Celery headers (e.g. `correlation_id`, `execution_id`).
- Workers emit lifecycle telemetry events:
  - `celery_task_prerun`
  - `celery_task_postrun`
  - `celery_task_failure`

Implemented:
- **`packages/execution-engine`**: `execution_engine.tasks.telemetry` registers Celery signal handlers.

### Tracing a request end-to-end (dashboard → worker)

1. **Dashboard action** (e.g. control execution) generates or reuses a `correlation_id`.
2. **API call** to `orchestrator-api` includes `X-Correlation-Id`.
3. **orchestrator-api logs** include the same `correlation_id`, plus `execution_id` and `task_id` when available.
4. **Celery dispatch** includes `correlation_id` / `execution_id` headers.
5. **Worker telemetry logs** include:
   - `event_type` = `celery_task_prerun` / `celery_task_postrun` / `celery_task_failure`
   - `correlation_id` / `execution_id` / `task_id`
6. **audit-engine logs** can use the same `correlation_id` to attach audit trail events back to the original action.

