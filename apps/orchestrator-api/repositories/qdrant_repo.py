from __future__ import annotations

import uuid
from typing import Optional, Sequence

from qdrant_client import AsyncQdrantClient
from qdrant_client.http import models as qmodels

from core.config import get_settings
from models.memory import MemoryType
from repositories.vector_interface import BaseVectorRepository


class QdrantRepository(BaseVectorRepository):
    def __init__(
        self,
        *,
        client: Optional[AsyncQdrantClient] = None,
        collection_name: Optional[str] = None,
        vector_size: int = 1536,
    ) -> None:
        settings = get_settings()

        self._vector_size = vector_size
        self._collection = collection_name or settings.QDRANT_COLLECTION
        self._client = client or AsyncQdrantClient(
            host=settings.QDRANT_HOST,
            port=settings.QDRANT_PORT,
            api_key=settings.QDRANT_API_KEY or None,
        )

    async def _ensure_collection(self) -> None:
        exists = await self._client.collection_exists(collection_name=self._collection)
        if exists:
            return

        await self._client.create_collection(
            collection_name=self._collection,
            vectors_config=qmodels.VectorParams(
                size=self._vector_size,
                distance=qmodels.Distance.COSINE,
            ),
        )

    async def save_memory(
        self,
        *,
        content: str,
        embedding: Sequence[float],
        metadata_payload: Optional[dict] = None,
        memory_type: MemoryType = MemoryType.prompt,
        source_execution_id: Optional[str] = None,
    ) -> str:
        await self._ensure_collection()

        payload = {
            "content": content,
            "memory_type": memory_type.value,
            "metadata_payload": metadata_payload or {},
            "source_execution_id": source_execution_id,
        }

        point_id = str(uuid.uuid4())

        await self._client.upsert(
            collection_name=self._collection,
            points=[
                qmodels.PointStruct(
                    id=point_id,
                    vector=list(embedding),
                    payload=payload,
                )
            ],
        )

        return point_id

    async def similarity_search(
        self,
        *,
        embedding: Sequence[float],
        limit: int = 10,
        memory_type: Optional[MemoryType] = None,
    ) -> list[dict]:
        await self._ensure_collection()

        query_filter: Optional[qmodels.Filter] = None
        if memory_type is not None:
            query_filter = qmodels.Filter(
                must=[
                    qmodels.FieldCondition(
                        key="memory_type",
                        match=qmodels.MatchValue(value=memory_type.value),
                    )
                ]
            )

        hits = await self._client.search(
            collection_name=self._collection,
            query_vector=list(embedding),
            limit=limit,
            query_filter=query_filter,
            with_payload=True,
            with_vectors=False,
        )

        results: list[dict] = []
        for hit in hits:
            results.append(
                {
                    "id": str(hit.id),
                    "score": hit.score,
                    "payload": hit.payload or {},
                }
            )
        return results

