from __future__ import annotations

from typing import Any, Protocol, TypedDict

from ..reports.validation_report import ValidationReport


class PostExecutionPayload(TypedDict):
    """
    Common post-execution payload shape for regression validation.

    `before` and `after` are snapshots of system state (structure only).
    """

    before: Any
    after: Any
    metadata: dict[str, Any]


class BaseValidator(Protocol):
    def validate(self, payload: PostExecutionPayload) -> ValidationReport:
        """Validate a post-execution payload and return a structured ValidationReport."""

