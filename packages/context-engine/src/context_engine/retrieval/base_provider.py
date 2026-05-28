from __future__ import annotations

from typing import Protocol, Sequence


class BaseContextProvider(Protocol):
    """
    Retrieval interface for context sources.

    Providers must return deterministic, content-addressable payloads (e.g.,
    stable ordering, stable ids) given the same inputs.
    """

    async def list_keys(self) -> Sequence[str]:
        """Return stable keys available from this provider."""

    async def read(self, key: str) -> str:
        """Return the raw content for a given key."""

