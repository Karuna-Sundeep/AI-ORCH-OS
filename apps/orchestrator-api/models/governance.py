from __future__ import annotations

import enum
from typing import Optional

from sqlalchemy import Enum, Index, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class GovernanceRuleState(str, enum.Enum):
    draft = "draft"
    active = "active"
    disabled = "disabled"


class LogLevel(str, enum.Enum):
    debug = "debug"
    info = "info"
    warning = "warning"
    error = "error"


class GovernanceRule(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "governance_rules"

    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    state: Mapped[GovernanceRuleState] = mapped_column(
        Enum(GovernanceRuleState, name="governance_rule_state"),
        default=GovernanceRuleState.draft,
        nullable=False,
    )

    # Policy definition is stored as JSON for flexibility (engine comes later).
    policy: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)


class ExecutionLog(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "execution_logs"

    execution_id: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    source: Mapped[str] = mapped_column(String(200), nullable=False, default="orchestrator-api")
    level: Mapped[LogLevel] = mapped_column(
        Enum(LogLevel, name="execution_log_level"),
        default=LogLevel.info,
        nullable=False,
    )
    message: Mapped[str] = mapped_column(Text, nullable=False)

    context: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    __table_args__ = (Index("ix_exec_log_exec_level", "execution_id", "level"),)

