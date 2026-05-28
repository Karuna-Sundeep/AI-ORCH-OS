from __future__ import annotations

from ..compilers.template_compiler import TemplatePromptCompiler


class GeminiPromptCompiler(TemplatePromptCompiler):
    """
    Gemini specialization scaffold.
    """

    template_name: str = "base_system_prompt.jinja"

