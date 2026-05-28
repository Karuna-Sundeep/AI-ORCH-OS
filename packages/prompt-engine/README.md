# Prompt Engine

`prompt-engine` compiles structured, governance-aware context into **deterministic prompts**.

## Deterministic prompt compilation

- Accepts a typed `ContextPayload` describing architecture constraints, workflow definitions, governance rules, execution history, and forbidden actions.
- Renders prompts via a strict template boundary (Jinja2) so the same payload produces the same prompt string.
- Separates **constraints** from **context** from **user input** to reduce ambiguity and improve auditability.

This package intentionally does **not** call any LLM APIs and does not fetch data from databases. It only performs deterministic templating and assembly.

