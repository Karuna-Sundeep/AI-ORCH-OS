# /audits

This folder contains audit artifacts and attestations produced by deterministic orchestration and governance checks.

Architectural purpose in a deterministic orchestration system:

- Stores evidence of “why” decisions were made (policy evaluations, validations, approvals, and exceptions).
- Enables traceability by linking audits to specific workflows, inputs, and produced outputs.
- Keeps audit trails distinct from logs (`/logs`) and curated context (`/context`), preserving clear semantics.
- Supports compliance-oriented review and reproducible verification over time.

No audit format or tooling is implemented yet; this is a placeholder boundary.
