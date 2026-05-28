from __future__ import annotations

import enum
from typing import Optional

from sqlalchemy import Enum, Index, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class ContextDocKind(str, enum.Enum):
    architecture = "architecture"
    contract = "contract"
    workflow_family = "workflow_family"
    governance = "governance"
    milestone = "milestone"
    other = "other"


class ContextDocument(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "context_documents"

    kind: Mapped[ContextDocKind] = mapped_column(
        Enum(ContextDocKind, name="context_doc_kind"),
        default=ContextDocKind.other,
        nullable=False,
    )

    # Stable identity for deterministic orchestration & referencing.
    document_key: Mapped[str] = mapped_column(String(256), nullable=False, index=True)
    title: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)

    content: Mapped[str] = mapped_column(Text, nullable=False, default="")
    content_type: Mapped[str] = mapped_column(String(100), nullable=False, default="text/markdown")

    tags: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    __table_args__ = (Index("ix_context_kind_key", "kind", "document_key", unique=True),)


class PromptRole(str, enum.Enum):
    system = "system"
    user = "user"
    assistant = "assistant"
    tool = "tool"


class PromptHistory(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "prompt_history"

    execution_id: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    agent: Mapped[str] = mapped_column(String(200), nullable=False, default="")

    role: Mapped[PromptRole] = mapped_column(
        Enum(PromptRole, name="prompt_role"),
        default=PromptRole.user,
        nullable=False,
    )

    prompt: Mapped[str] = mapped_column(Text, nullable=False, default="")
    response: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    prompt_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)
    audit_metadata: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    __table_args__ = (Index("ix_prompt_exec_agent", "execution_id", "agent"),)

