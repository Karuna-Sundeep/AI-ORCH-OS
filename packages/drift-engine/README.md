# Drift Engine

`drift-engine` is the architectural immune system for the software factory: it detects drift, inconsistencies, and emerging technical debt signals.

## Role

- Defines standard drift anomaly and reporting models.
- Provides a detector interface so multiple drift detectors can be composed.
- Translates drift reports into actionable alerts and remediation recommendations.

## Architectural diffing ("Shadow Architecture" prevention)

In addition to detectors, `drift-engine` provides **differs** that compare explicit *before* vs *after* snapshots:

- **Schema/model diffs** (scaffold): compare schema snapshots to detect silent DB/model drift.
- **Code structure diffs** (scaffold): compare structural manifests to detect undeclared modules/dependency shifts.

This prevents “Shadow Architectures” by enforcing that changes are visible as deterministic, reviewable `DiffReport` entries rather than implicit side-effects.

Constraint reminder: this package contains no AST parsing, LLM calls, or persistence, and is not wired into `orchestrator-api` or `audit-engine` yet.

