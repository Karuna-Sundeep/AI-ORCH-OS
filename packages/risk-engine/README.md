# Risk Engine

`risk-engine` standardizes automated risk analysis used to gate high-risk orchestration changes.

## Role

- Aggregates risk factors into a normalized **0–100** risk score.
- Applies deterministic threshold policies to transition actions into:
  - `AUDIT_REQUIRED` (requires audit loop)
  - `MANUAL_APPROVAL` (requires explicit human approval)

Constraint reminder: this package defines interfaces and models only; it does not implement weighting formulas yet.

