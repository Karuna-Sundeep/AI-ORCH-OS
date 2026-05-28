# Governance Engine

`governance-engine` is the deterministic law enforcement layer for AI agents and orchestration workflows.

## Role in deterministic orchestration

- Defines **standard policy models** (rule identity, severity, scope, evaluation type).
- Provides a **policy interface** that can be implemented by concrete rules (UI contract, dependency, plugin boundary, etc.).
- Evaluates an execution payload against a registry of policies and returns a structured **compliance report**.

This package intentionally includes **no database**, **no file scanning**, and **no AST parsing**. It focuses on pure domain models and deterministic evaluation interfaces.

