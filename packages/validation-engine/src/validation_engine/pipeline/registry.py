from __future__ import annotations

from dataclasses import dataclass

from ..validators.contract_validator import ContractValidator
from ..validators.dependency_validator import DependencyValidator
from ..validators.naming_validator import NamingValidator
from ..validators.schema_validator import SchemaValidator
from .pipeline_models import RegressionConfig


@dataclass(frozen=True)
class ValidatorRegistry:
    """
    Deterministic registry for loading validators by name.

    Constraint: no dynamic import logic yet; this is an explicit mapping.
    """

    def load(self, config: RegressionConfig):
        mapping = {
            "ContractValidator": ContractValidator(),
            "DependencyValidator": DependencyValidator(),
            "NamingValidator": NamingValidator(),
            "SchemaValidator": SchemaValidator(),
        }

        # Deterministic order: exactly as listed in config.
        validators = []
        for name in config.enabled_validators:
            if name not in mapping:
                raise ValueError(f"Unknown validator: {name}")
            validators.append((name, mapping[name]))
        return validators

