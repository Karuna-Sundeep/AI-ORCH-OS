from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class EnhancedPrompt:
    system: str
    user: str
    metadata: dict[str, Any]


class PromptEnhancer:
    """
    Enriches remediation prompts with specific context, deterministically.

    Scaffold: does not call any LLM provider.
    """

    def enhance(self, *, base_system: str, base_user: str, context: dict[str, Any]) -> EnhancedPrompt:
        # Placeholder: future implementation will select stable context slices.
        return EnhancedPrompt(system=base_system, user=base_user, metadata={"context_keys": sorted(context.keys())})

