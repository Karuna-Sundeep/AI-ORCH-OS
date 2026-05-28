from __future__ import annotations

from typing import Optional, Sequence

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from models.memory import MemoryType, SemanticMemory
from repositories.vector_interface import BaseVectorRepository


class PgVectorRepository(BaseVectorRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save_memory(
        self,
        *,
        content: str,
        embedding: Sequence[float],
        metadata_payload: Optional[dict] = None,
        memory_type: MemoryType = MemoryType.prompt,
        source_execution_id: Optional[str] = None,
    ) -> SemanticMemory:
        record = SemanticMemory(
            content=content,
            embedding=list(embedding),
            metadata_payload=metadata_payload or {},
            memory_type=memory_type,
            source_execution_id=source_execution_id,
        )
        self._session.add(record)
        await self._session.flush()
        return record

    async def similarity_search(
        self,
        *,
        embedding: Sequence[float],
        limit: int = 10,
        memory_type: Optional[MemoryType] = None,
    ) -> list[SemanticMemory]:
        query_vec = list(embedding)

        stmt: Select[tuple[SemanticMemory]] = select(SemanticMemory)
        if memory_type is not None:
            stmt = stmt.where(SemanticMemory.memory_type == memory_type)

        # Smaller cosine distance => more similar.
        stmt = (
            stmt.order_by(SemanticMemory.embedding.cosine_distance(query_vec))
            .limit(limit)
        )

        result = await self._session.execute(stmt)
        return list(result.scalars().all())


