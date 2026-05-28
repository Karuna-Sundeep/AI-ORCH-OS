from __future__ import annotations

from pathlib import Path
from typing import Sequence

import aiofiles

from .base_provider import BaseContextProvider


class FileContextProvider(BaseContextProvider):
    """
    File-based context provider intended to read markdown/text artifacts from the
    monorepo `/context` folder.

    Note: This is a scaffold; it does not impose a file naming convention yet.
    """

    def __init__(self, context_root: Path) -> None:
        self._root = context_root

    async def list_keys(self) -> Sequence[str]:
        # Scaffold: real implementation will define deterministic key mapping.
        return []

    async def read(self, key: str) -> str:
        # Scaffold: the key->path mapping is intentionally not implemented yet.
        path = self._root / key
        async with aiofiles.open(path, mode="r", encoding="utf-8") as f:
            return await f.read()

