from __future__ import annotations

from ..compilers.template_compiler import TemplatePromptCompiler


class CursorPromptCompiler(TemplatePromptCompiler):
    """
    Cursor specialization scaffold (tool-using executor prompts).
    """

    template_name: str = "base_system_prompt.jinja"

