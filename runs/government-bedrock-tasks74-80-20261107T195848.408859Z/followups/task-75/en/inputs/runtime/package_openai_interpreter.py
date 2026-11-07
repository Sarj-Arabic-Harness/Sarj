"""One direct structured-output request for the eight package user controllers.

The transport, timeout, no-tools boundary, credential handling and usage accounting
are shared with the original two-task interpreter. Only its semantic contract
changes. Never give this adapter a task record, database or expected labels.
"""
from .semantic_interpreter import OpenAIInterpreter
from . import package_interpreter as contract


class OpenAIPackageInterpreter(OpenAIInterpreter):
    _prompt = contract.SYSTEM_PROMPT
    _schema_template = contract.INTERPRETATION_SCHEMA
    _api_schema_builder_version = contract.API_SCHEMA_BUILDER_VERSION
    _evidence_normalization_version = contract.EVIDENCE_NORMALIZATION_VERSION

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("max_output_tokens", 4096)
        super().__init__(*args, **kwargs)

    def _build_schema(self, messages):
        return contract.api_interpretation_schema(messages)

    def _expand(self, value, messages):
        return contract.expand_compact_interpretation(value, messages)

    def _validate(self, value, messages):
        return contract.validate_decision(value, messages)

    def _audit_rejected(self, value, messages):
        # A failed semantic-contract value is not promoted into a trusted receipt.
        # Valid compact model data remains in the adapter's private call audit.
        return None

    def metadata(self):
        return {**super().metadata(), "profile": "eight_scenario_packages",
                "controller_contract": "semantic_slots_with_fixed_rules"}
