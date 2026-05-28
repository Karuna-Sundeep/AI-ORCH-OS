# /apps

This folder contains deployable, runtime-facing applications for the AI-Orchestrated Software Factory.

Architectural purpose in a deterministic orchestration system:

- Defines the external system boundaries (APIs, UIs, and operator surfaces).
- Hosts composition and wiring only (assembling packages/agents into a runnable unit), keeping core orchestration logic in `/packages`.
- Enforces deterministic execution semantics at the edge (explicit inputs/outputs, versioned contracts, auditable request handling).
- Keeps app-level concerns isolated (routing, transport, presentation) from workflow/kernel behavior.

Subfolders are placeholders for individual applications (e.g., dashboard, orchestrator API, audit engine).
