"""Trusted subset of the original CorePack, retaining its tools/users/graders."""
import json
import math
from copy import deepcopy
from pathlib import Path
import sys
import tempfile

from integrations.education_workflows.pack import CorePack, handler
from integrations.pilot_data.conversational import ConversationalSourceUser
from integrations.pilot_data.conversational_grading import checks, retain_semantic_review
from integrations.pilot_data.prepare import (
    DataPreparationError, OUTPUT_REF, PACK_MANIFEST_REF, PILOT_MANIFEST_REF,
    PILOT_PACK_ID, inspect_data, object_digest,
)
from runtime.packs import read_asset
from runtime.adapters import CommandAgent, InspectTransport


class _EngineeringControl(CommandAgent):
    def __init__(self, root, mode="positive"):
        if mode not in {"positive", "negative"}:
            raise ValueError("Unknown engineering-control mode")
        self._log_dir = tempfile.TemporaryDirectory(prefix="sarj-pilot-control-")
        super().__init__([sys.executable, "-u", "-m", "examples.agent_control", mode,
                          OUTPUT_REF + "/tasks.ar.json"],
                         cwd=root, stderr_path=Path(self._log_dir.name) / "stderr.log",
                         request_timeout=60)

    def close(self):
        try:
            super().close()
        finally:
            self._log_dir.cleanup()


class PilotCorePack(CorePack):
    supported_user_modes = frozenset({'scripted', 'hybrid', 'conversational'})

    def configure_user(self, settings):
        if not isinstance(settings, dict) or settings.get('mode') != 'conversational':
            return super().configure_user(settings)
        if set(settings) - {'mode', 'model', 'base_url', 'request_timeout', 'max_output_tokens', 'max_attempts'}:
            raise ValueError('Unsupported conversational user settings')
        if not isinstance(settings.get('model'), str) or not settings['model'].strip():
            raise ValueError('Conversational users require a separately configured model')
        timeout, tokens = settings.get('request_timeout', 60), settings.get('max_output_tokens', 4096)
        attempts = settings.get('max_attempts', 2)
        if (isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or
                not math.isfinite(timeout) or not 1 <= timeout <= 60 or type(tokens) is not int or
                not 256 <= tokens <= 8192 or type(attempts) is not int or not 1 <= attempts <= 3):
            raise ValueError('Invalid conversational user time/output/retry budget')
        self.user_settings = deepcopy(settings)
        self.user_transport_factory = None
        self.bindings = {'handler_factory': handler, 'domains': {'education', 'healthcare'},
                         'simulator_factory': self.make_user}

    def bind_user_transport(self, factory):
        if self.user_settings['mode'] != 'conversational':
            return super().bind_user_transport(factory)
        if not callable(factory):
            raise ValueError('User transport factory must be callable')
        self.user_transport_factory = factory

    def make_user(self, task, state):
        if self.user_settings['mode'] != 'conversational':
            return super().make_user(task, state)
        settings = self.user_settings
        factory = self.user_transport_factory
        transport = factory() if factory else InspectTransport(settings['model'], base_url=settings.get('base_url'),
            generation={'max_tokens': settings.get('max_output_tokens', 4096), 'temperature': 0})
        return ConversationalSourceUser(task, state, transport,
            request_timeout=settings.get('request_timeout', 60), max_attempts=settings.get('max_attempts', 2))

    def grade(self, task, record, reviews=None):
        return retain_semantic_review(task, record, super().grade(task, record, reviews))

    def validate_agent(self, spec):
        # Unlike the generic source pack, this subset supplies an explicit
        # authored positive control. The pilot CLI labels it engineering-only.
        if spec.get("type") == "reference":
            return
        return super().validate_agent(spec)

    def reference(self, task):
        # This deliberately uses private authored control material. The portable
        # CLI permits it only with execution_purpose=engineering_control.
        return _EngineeringControl(self.root)

    def execution_key(self, task):
        # The subset does not create a new underlying case or benchmark version.
        if task["domain_context"]["pilot_family"] in {"ES2", "ET6"}:
            return "sarj-agent500-ar", task["task_id"]
        return super().execution_key(task)

    def provenance(self):
        result = super().provenance()
        receipt = json.loads((self.root / OUTPUT_REF / "receipt.json").read_text())
        result["pilot_source_data"] = receipt
        return result


def register(registry, root):
    root = Path(root).resolve()
    report = inspect_data(root)
    if report["status"] != "ready":
        paths = ", ".join(item["path"] for item in report["missing"])
        raise DataPreparationError("Selected education/healthcare source data is missing: " + paths)
    manifest_path = root / PILOT_MANIFEST_REF
    if not manifest_path.is_file():
        raise DataPreparationError("Run scripts/prepare_pilot_data.py --prepare before registering the pilot pack")
    manifest = json.loads(read_asset(root, PILOT_MANIFEST_REF).read_text())
    expected = deepcopy(json.loads(read_asset(root, PACK_MANIFEST_REF).read_text()))
    expected.update(pack_id=PILOT_PACK_ID, tasks_ref=OUTPUT_REF + "/tasks.ar.json")
    if manifest != expected:
        raise DataPreparationError("Prepared manifest differs from the original CorePack contract")
    pack = PilotCorePack(root, manifest, checker=checks, manifest_ref=PILOT_MANIFEST_REF)
    receipt = json.loads(read_asset(root, OUTPUT_REF + "/receipt.json").read_text())
    hashes = {task["task_id"]: object_digest(task) for task in pack.tasks()}
    if (hashes != receipt["selected_task_sha256"] or hashes != report["selected_task_sha256"]
            or receipt["files"] != report["verified_files"]):
        raise DataPreparationError("Prepared task subset differs from its selected source records")
    pack.configure_user({"mode": "scripted"})
    registry.register(pack)
