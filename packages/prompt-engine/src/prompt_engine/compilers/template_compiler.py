from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from ..models.context_payloads import ContextPayload
from .base_compiler import BasePromptCompiler


@dataclass(frozen=True)
class TemplatePromptCompiler(BasePromptCompiler):
    template_name: str = "base_system_prompt.jinja"
    templates_dir: Path = Path(__file__).resolve().parents[1] / "templates"

    def _env(self) -> Environment:
        # StrictUndefined makes missing fields deterministic (hard error) vs silent empty.
        return Environment(
            loader=FileSystemLoader(str(self.templates_dir)),
            undefined=StrictUndefined,
            autoescape=False,
            trim_blocks=True,
            lstrip_blocks=True,
        )

    def compile(self, payload: ContextPayload) -> str:
        env = self._env()
        template = env.get_template(self.template_name)

        data = payload.model_dump(mode="json")
        rendered = template.render(**data)

        # Normalize trailing whitespace to reduce platform differences.
        return "\n".join(line.rstrip() for line in rendered.splitlines()).strip() + "\n"

