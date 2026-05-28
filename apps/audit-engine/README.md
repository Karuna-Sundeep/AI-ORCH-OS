# Audit Engine

`audit-engine` is a macro-level audit service that evaluates system compatibility, detects drift, and validates milestone readiness.

## Responsibilities

- **Compatibility audits**: check macro compatibility assumptions across modules (scaffold).
- **Security audits**: identify high-level security posture issues (scaffold).
- **Drift audits**: detect architectural drift from declared constraints (scaffold).
- **Milestone audits**: validate milestone readiness and completeness (scaffold).
- **Risk scoring**: determine whether automated rollback or human approval is required based on severity thresholds.
- **Remediation guidance**: generate structured fix recommendations for critical findings.

Constraint reminder: this scaffold contains no persistence, scanning, or cross-service calls yet.

## Local startup

From `apps/audit-engine`:

```bash
uvicorn api.main:app --reload --port 8001
```

