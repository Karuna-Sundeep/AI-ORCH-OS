# Workflow Kernel

`workflow-kernel` is the pure-domain state machine engine that governs task lifecycle transitions in a deterministic orchestration system.

## Role in deterministic orchestration governance

- Enforces a **single legal transition graph** for task states (no illegal jumps).
- Produces structured **audit events** for every accepted state change, retry attempt, and rollback readiness signal.
- Keeps orchestration deterministic by requiring explicit inputs to transitions and by producing consistent event payloads (same input state + action → same output state + event).

## LangGraph foundation

In addition to the procedural `WorkflowStateMachine`, this package now includes a LangGraph-backed state transition backbone:

- `workflow_kernel.engine.graph_factory.GraphFactory` builds a `StateGraph` that mirrors the `TaskState` transition rules.
- `workflow_kernel.engine.nodes` contains deterministic, logging-only node functions (no agent calls yet).

This enables higher layers to compile/execute the orchestration as an explicit graph while keeping the domain logic deterministic and auditable.

## Recovery, milestones, and rollback

`workflow-kernel` also defines recovery interfaces for restoring execution snapshots to a known safe milestone:

- `workflow_kernel.recovery.CheckpointStore`: persistence boundary for `OrchestrationState` snapshots (scaffold).
- `workflow_kernel.recovery.RollbackManager`: interface to rollback a workflow family or task to a `target_milestone_id` (scaffold).
- LangGraph includes a dedicated **Rollback node** that triggers when `governance_results` indicates an `audit_violation` or `critical_failure`.

Constraint reminder: rollback is interface-only for now (no filesystem backups, no database transactions).

This package intentionally contains **no persistence**, **no schedulers**, and **no cross-package coupling**. It is designed to be embedded by higher-level orchestration layers.

