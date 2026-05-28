from __future__ import annotations

from typing import Protocol


class LLMProvider(Protocol):
    """
    Abstract LLM interaction surface.

    This service must remain provider-agnostic; Gemini/Google SDK integration is
    intentionally NOT implemented here.
    """

    async def complete(self, *, system: str, user: str) -> str:
        """Return a completion string for the given system/user inputs."""

