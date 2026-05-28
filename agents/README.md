# /agents

This folder contains agent “personas” and runtime wrappers used by the factory (human-facing or model-facing operators).

Architectural purpose in a deterministic orchestration system:

- Defines role-scoped agent behaviors as modular components that can be invoked by workflows.
- Separates agent identity/capability boundaries from the underlying engines in `/packages`.
- Keeps execution deterministic by requiring explicit prompts, tool permissions, and input context for every run.
- Supports auditing and replay by treating agent invocations as structured actions with traceable artifacts.

Subfolders are placeholders for specific agent roles (e.g., strategist, validator, executor).
