# Gemini Validator (Agent Service)

`gemini-validator` is a deterministic validation and remediation-planning service used in the automated QA loop.

## Role in the software factory

- Runs **analyzers** to detect drift and assess readiness.
- Runs **validators** to ensure executions comply with constraints, governance rules, and frozen contracts.
- Produces deterministic **remediation tasks** (rollback/fix plans) when validation fails.
- Keeps the LLM interaction surface abstract behind an interface so the underlying provider can be swapped without changing domain logic.

Constraint reminder: this scaffold contains **no Gemini SDK / HTTP calls**, and is not wired into Celery or FastAPI yet.

