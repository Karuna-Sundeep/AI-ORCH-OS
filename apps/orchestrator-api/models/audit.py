from __future__ import annotations

import enum
from typing import Optional

from sqlalchemy import Enum, Index, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class AuditStatus(str, enum.Enum):
    pending = "pending"
    passed = "passed"
    failed = "failed"
    skipped = "skipped"


class ValidationStatus(str, enum.Enum):
    valid = "valid"
    invalid = "invalid"
    warning = "warning"


class AuditResult(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "audit_results"

    execution_id: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    subject_type: Mapped[str] = mapped_column(String(100), nullable=False)
    subject_id: Mapped[str] = mapped_column(String(128), nullable=False)

    status: Mapped[AuditStatus] = mapped_column(
        Enum(AuditStatus, name="audit_status"),
        default=AuditStatus.pending,
        nullable=False,
    )

    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    details: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    __table_args__ = (Index("ix_audit_subject", "subject_type", "subject_id"),)


class ValidationResult(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "validation_results"

    execution_id: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    validator: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[ValidationStatus] = mapped_column(
        Enum(ValidationStatus, name="validation_status"),
        default=ValidationStatus.valid,
        nullable=False,
    )

    message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    fields: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    __table_args__ = (Index("ix_validation_exec_validator", "execution_id", "validator"),)


class MilestoneRecord(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "milestone_records"

    execution_id: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    milestone: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False, default="recorded")

    payload: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    __table_args__ = (Index("ix_milestone_exec_name", "execution_id", "milestone"),)

