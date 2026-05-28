from __future__ import annotations

import enum
from typing import Optional

from pgvector.sqlalchemy import Vector
from sqlalchemy import Enum, Index, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class MemoryType(str, enum.Enum):
    architecture = "architecture"
    execution_summary = "execution_summary"
    prompt = "prompt"
    audit = "audit"
    governance = "governance"


class SemanticMemory(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "semantic_memory"

    content: Mapped[str] = mapped_column(Text, nullable=False, default="")

    # 1536 dims for forward-compatibility with common embedding sizes (e.g., OpenAI 1536).
    embedding: Mapped[list[float]] = mapped_column(Vector(1536), nullable=False)

    metadata_payload: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    memory_type: Mapped[MemoryType] = mapped_column(
        Enum(MemoryType, name="memory_type"),
        default=MemoryType.prompt,
        nullable=False,
        index=True,
    )

    source_execution_id: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        index=True,
    )

    __table_args__ = (
        Index("ix_semantic_memory_type_created", "memory_type", "created_at"),
    )

