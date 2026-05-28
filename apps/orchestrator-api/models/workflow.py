from __future__ import annotations

import enum
import uuid
from typing import Optional

from sqlalchemy import Enum, ForeignKey, Index, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class WorkflowState(str, enum.Enum):
    draft = "draft"
    active = "active"
    deprecated = "deprecated"


class TaskState(str, enum.Enum):
    pending = "pending"
    queued = "queued"
    running = "running"
    succeeded = "succeeded"
    failed = "failed"
    canceled = "canceled"


class WorkflowFamily(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "workflow_families"

    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    state: Mapped[WorkflowState] = mapped_column(
        Enum(WorkflowState, name="workflow_state"),
        default=WorkflowState.draft,
        nullable=False,
    )
    version: Mapped[str] = mapped_column(String(50), default="0.1.0", nullable=False)

    metadata_json: Mapped[dict] = mapped_column(
        "metadata",
        JSONB,
        default=dict,
        nullable=False,
    )

    tasks: Mapped[list["TaskDefinition"]] = relationship(
        back_populates="workflow_family",
        cascade="all, delete-orphan",
    )


class TaskDefinition(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "task_definitions"

    workflow_family_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("workflow_families.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Deterministic orchestration: explicit IO contracts (no execution yet).
    input_schema: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    output_schema: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    # Optional dependency ordering hints (graph edges stored separately in registry).
    order_hint: Mapped[int] = mapped_column(default=0, nullable=False)

    workflow_family: Mapped["WorkflowFamily"] = relationship(back_populates="tasks")
    executions: Mapped[list["TaskExecution"]] = relationship(
        back_populates="task_definition",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_task_def_workflow_name", "workflow_family_id", "name", unique=True),
    )


class TaskExecution(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "task_executions"

    execution_id: Mapped[str] = mapped_column(String(128), nullable=False, index=True)

    task_definition_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("task_definitions.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    parent_task_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("task_executions.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    state: Mapped[TaskState] = mapped_column(
        Enum(TaskState, name="task_state"),
        default=TaskState.pending,
        nullable=False,
    )

    # Traceability fields
    attempt: Mapped[int] = mapped_column(default=1, nullable=False)
    inputs: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    outputs: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    error: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    task_definition: Mapped["TaskDefinition"] = relationship(back_populates="executions")
    parent_task: Mapped[Optional["TaskExecution"]] = relationship(
        remote_side="TaskExecution.id"
    )

    __table_args__ = (
        Index("ix_task_exec_execution_task", "execution_id", "task_definition_id"),
    )

