# Cursor Executor (Integration Layer)

`cursor-executor` is the deterministic bridge between orchestration workflows/queues and the actual code execution environment (Cursor).

## Responsibilities

- **Dispatch**: send compiled prompts and execution payloads to the executor environment via an abstract dispatcher interface.
- **Sessions**: track start/pause/resume/stop for execution sessions deterministically.
- **Ingestion**: parse structured implementation summaries returned by the executor.
- **Status translation**: map executor states back into core workflow/task states.
- **Retry orchestration**: coordinate retries for failed runs or unsafe/hallucinated edits.
- **Validation handoff**: prepare execution artifacts to be validated by `gemini-validator`.

Constraint reminder: this scaffold contains **no Cursor Agent APIs**, **no MCP client logic**, and **no filesystem writing**.

