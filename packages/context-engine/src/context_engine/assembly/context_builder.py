from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from ..retrieval.base_provider import BaseContextProvider
from ..logging import get_logger


@dataclass(frozen=True)
class AssembledContext:
    """
    Deterministic assembled context payload.

    This is intentionally minimal; future versions may include hashes,
    provenance, and structured sections.
    """

    payload: dict


class ContextBuilder:
    """
    Scaffold for merging file-based and DB-backed context into a deterministic
    payload for injection.
    """

    def __init__(
        self,
        *,
        file_provider: BaseContextProvider,
        db_provider: Optional[BaseContextProvider] = None,
    ) -> None:
        self._file = file_provider
        self._db = db_provider

    async def build(self) -> AssembledContext:
        log = get_logger(__name__)
        log.info("context_build_start")
        # Scaffold: deterministic merging rules will be implemented later.
        return AssembledContext(payload={})

