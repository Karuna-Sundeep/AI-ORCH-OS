# /workflows

This folder contains workflow definitions and templates that orchestrate engines and agents into repeatable processes.

Architectural purpose in a deterministic orchestration system:

- Represents the canonical “process layer” that composes modules from `/packages` and roles from `/agents`.
- Encodes deterministic execution graphs: explicit steps, inputs, outputs, preconditions, and failure handling.
- Provides versioned workflow families that can be replayed and audited against the same context snapshots.
- Separates workflow intent from application delivery concerns in `/apps`.

No workflow definitions are created yet; this is a placeholder boundary.
