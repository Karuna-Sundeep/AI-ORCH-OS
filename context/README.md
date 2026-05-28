# /context

This folder stores curated, versionable context artifacts that drive deterministic orchestration decisions.

Architectural purpose in a deterministic orchestration system:

- Centralizes the “inputs to reasoning” (architecture, contracts, governance rules, milestones, status, history).
- Enables reproducibility by making context explicit, structured, and referencable by workflows and agents.
- Provides stable, auditable snapshots of the information used to make decisions and generate outputs.
- Separates long-lived knowledge from transient execution artifacts (which belong in `/logs` and `/audits`).

Subfolders are placeholders for different context domains and historical records.
