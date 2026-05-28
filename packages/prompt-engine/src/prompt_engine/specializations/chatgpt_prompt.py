from __future__ import annotations

from ..compilers.template_compiler import TemplatePromptCompiler


class ChatGPTPromptCompiler(TemplatePromptCompiler):
    """
    ChatGPT specialization scaffold.

    Future versions may swap templates or apply deterministic post-processing
    specific to ChatGPT-style system prompts.
    """

    template_name: str = "base_system_prompt.jinja"

