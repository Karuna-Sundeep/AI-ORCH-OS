# /packages

This folder contains reusable, composable modules that implement the platform’s deterministic orchestration capabilities.

Architectural purpose in a deterministic orchestration system:

- Encapsulates domain-agnostic engines (workflow, context, prompts, validation, governance, execution, memory) as stable building blocks.
- Enforces clear contracts between modules (typed inputs/outputs, versioning boundaries, explicit side-effect interfaces).
- Enables deterministic replay by keeping engines pure where possible and by isolating side effects behind well-defined adapters.
- Supports independent evolution, testing, and replacement of modules without changing applications.

Subfolders are placeholders for each engine/SDK/contract package.
