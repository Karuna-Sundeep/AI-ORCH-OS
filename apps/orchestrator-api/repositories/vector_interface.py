from __future__ import annotations

from typing import Optional, Protocol, Sequence

from models.memory import MemoryType


class BaseVectorRepository(Protocol):
    async def save_memory(
        self,
        *,
        content: str,
        embedding: Sequence[float],
        metadata_payload: Optional[dict] = None,
        memory_type: MemoryType = MemoryType.prompt,
        source_execution_id: Optional[str] = None,
    ):
        """Persist a semantic memory record into the configured vector store."""

    async def similarity_search(
        self,
        *,
        embedding: Sequence[float],
        limit: int = 10,
        memory_type: Optional[MemoryType] = None,
    ):
        """Return nearest memories to the given embedding (cosine similarity/distance)."""

