from __future__ import annotations

from typing import Sequence

from .base_provider import BaseContextProvider


class DbContextProvider(BaseContextProvider):
    """
    Database/API-backed provider intended to interface with the orchestrator API.

    Constraint: This scaffold intentionally does not perform HTTP calls or DB
    queries yet, and it does not import from `orchestrator-api`.
    """

    def __init__(self) -> None:
        pass

    async def list_keys(self) -> Sequence[str]:
        return []

    async def read(self, key: str) -> str:
        raise NotImplementedError("DbContextProvider is a scaffold (no DB/API yet).")

