# Orchestrator API (FastAPI)

Foundational scaffold for the AI-Orchestrated Software Factory control-plane API.

## Architecture

This service is structured as a modular, dependency-injection-ready FastAPI backend:

- **`core/`**: environment settings + structured logging primitives
- **`routers/`**: HTTP route modules (API surface)
- **`schemas/`**: request/response DTOs (Pydantic models)
- **`models/`**: domain models (no persistence implied)
- **`services/`**: orchestration-facing service layer (business logic boundary; currently empty)
- **`repositories/`**: persistence abstractions (no database connections yet)
- **`validators/`**: validation policies and checks (currently empty)
- **`audit_pipelines/`**: audit record generation pipelines (currently empty)
- **`orchestration/`**: workflow/agent coordination façade (currently empty)
- **`governance/`**: policy evaluation/approval boundaries (currently empty)
- **`workflow_runtime/`**: workflow execution runtime shell (currently empty)

Constraint reminder: this scaffold intentionally contains **no** workflow execution, agent coordination, or database integration yet.

## Local startup

From `apps/orchestrator-api`:

```bash
uvicorn main:app --reload --port 8000
```

Health check:

```bash
curl http://localhost:8000/health
```

