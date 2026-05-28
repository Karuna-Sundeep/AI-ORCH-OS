from __future__ import annotations

from typing import Protocol

from ..models.context_payloads import ContextPayload


class BasePromptCompiler(Protocol):
    def compile(self, payload: ContextPayload) -> str:
        """Return a deterministic prompt string for the given payload."""

