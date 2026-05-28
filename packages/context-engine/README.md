# Context Engine

`context-engine` is the centralized registry, tracking, retrieval, and assembly layer for deterministic context injection across the AI-Orchestrated Software Factory.

## Role in deterministic orchestration

- **Registry**: provides stable identifiers for architecture, workflow-family, and contract artifacts.
- **Tracking**: captures implementation and milestone state as explicit, versionable signals.
- **Retrieval**: abstracts how context is fetched (file-based from `/context` and future DB/API-backed sources).
- **Assembly**: merges multiple sources into a **deterministic payload** suitable for workflows/agents (same inputs → same assembled output).

This package is intentionally scaffold-only: it defines interfaces and domain boundaries without implementing database querying, LLM integration, or cross-package coupling to `orchestrator-api`.

