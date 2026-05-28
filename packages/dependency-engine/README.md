# Dependency Engine

`dependency-engine` tracks architectural dependencies as a deterministic directed graph.

## Role in architectural safety

- Provides a canonical dependency graph across workflows, plugins, contracts, schemas, and modules.
- Supports blast-radius (impact) analysis: if a node changes, identify all downstream dependents.
- Exports graph structure into a JSON format suitable for future visualization (React Flow / D3).

Constraint reminder: this package is pure in-memory domain logic (NetworkX) and does not persist to databases or wire into the orchestrator yet.

