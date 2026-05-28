# Validation Engine

`validation-engine` is a collection of **stateless**, reusable validation instruments used to verify deterministic constraints across payloads (contracts, schemas, naming, dependencies).

## Design goals

- **Pure domain logic**: validators take an input payload and return a structured report.
- **Deterministic output**: the same payload produces the same ordered issues.
- **Composability**: validators can be run independently or combined by higher-level orchestration layers.

Constraint reminder: this package intentionally does **not** scan files, parse ASTs/regex, or query databases, and is not wired into `governance-engine` yet.

## Regression governance pipeline

`validation-engine` also provides a lightweight regression orchestration layer:

- `validation_engine.pipeline.RegressionOrchestrator` runs a deterministic suite of validators
  against a common **post-execution payload** (`before`/`after` snapshots).
- The unified output is a `RegressionResult`, which can be used as a final gatekeeper step
  after an execution completes (pass/fail + summaries).

