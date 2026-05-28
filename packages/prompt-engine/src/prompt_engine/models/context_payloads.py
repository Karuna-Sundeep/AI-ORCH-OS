from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class ArchitectureConstraints(BaseModel):
    invariants: List[str] = Field(default_factory=list)
    non_goals: List[str] = Field(default_factory=list)
    tech_stack: Dict[str, str] = Field(default_factory=dict)


class WorkflowDefinition(BaseModel):
    workflow_family: str
    version: str = "0.1.0"
    tasks: List[Dict[str, Any]] = Field(default_factory=list)


class FrozenUIContracts(BaseModel):
    """
    Placeholder for UI/API contracts that must not change without explicit approval.
    """

    contracts: List[Dict[str, Any]] = Field(default_factory=list)


class GovernanceRules(BaseModel):
    forbidden_actions: List[str] = Field(default_factory=list)
    required_checks: List[str] = Field(default_factory=list)
    policy_notes: List[str] = Field(default_factory=list)


class ExecutionHistory(BaseModel):
    execution_id: Optional[str] = None
    events: List[Dict[str, Any]] = Field(default_factory=list)


class ContextPayload(BaseModel):
    """
    Canonical input payload for deterministic prompt compilation.
    """

    architecture: ArchitectureConstraints = Field(default_factory=ArchitectureConstraints)
    workflow: Optional[WorkflowDefinition] = None
    ui_contracts: FrozenUIContracts = Field(default_factory=FrozenUIContracts)
    governance: GovernanceRules = Field(default_factory=GovernanceRules)
    execution_history: ExecutionHistory = Field(default_factory=ExecutionHistory)

    user_input: str = ""

