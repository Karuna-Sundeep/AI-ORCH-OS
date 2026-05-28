from __future__ import annotations

from typing import Protocol


class PromptDispatcher(Protocol):
    """
    Abstract dispatcher for sending compiled prompts to an executor environment.

    Constraint: no direct Cursor Agent API or MCP integration is implemented here.
    """

    async def dispatch(self, *, session_id: str, system: str, user: str) -> None:
        """Send a compiled prompt to the executor within the given session."""

