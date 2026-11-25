"""The current domain200 selection with the repaired conversational simulator."""
import json
import math
from collections import Counter
from copy import deepcopy
from pathlib import Path
import sys
import tempfile

from integrations.education_workflows.pack import CorePack, handler
from .conversational import ConversationalSourceUser, VERSION
from .conversational_grading import checks, retain_semantic_review
from runtime.packs import EvaluationPack, read_asset
from integrations.education_workflows.user import EducationUser
from integrations.interactive500.user import SourceUser
from runtime.adapters import CommandAgent, InspectTransport


CORE_MANIFEST = "packs/agent500/ar/manifest.json"
SELECTION = "configs/benchmark/domain200/ar.json"
PACK_ID = "sarj-full500-core-ar"


class _EngineeringControl(CommandAgent):
    def __init__(self, root, mode="positive"):
        if mode not in {"positive", "negative"}:
            raise ValueError("Unknown engineering-control mode")
        self._log_dir = tempfile.TemporaryDirectory(prefix="sarj-core-control-")
        super().__init__([sys.executable, "-u", "-m", "examples.agent_control", mode,
                          "packs/agent500/ar/tasks.json"],
                         cwd=root, stderr_path=Path(self._log_dir.name) / "stderr.log",
                         request_timeout=60)

    def close(self):
        try:
            super().close()
        finally:
            self._log_dir.cleanup()


class ConversationalCorePack(CorePack):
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
        if factory:
            transport = factory()
        else:
            model = settings['model']
            generation = {'max_tokens': settings.get('max_output_tokens', 4096)}
            # Bedrock Converse rejects explicit temperature for GPT-5.6 Luna.
            if not (model.startswith('bedrock/') and model.endswith('openai.gpt-5.6-luna')):
                generation['temperature'] = 0
            transport = InspectTransport(model, base_url=settings.get('base_url'), generation=generation)
        return ConversationalSourceUser(task, state, transport,
            request_timeout=settings.get('request_timeout', 60), max_attempts=settings.get('max_attempts', 2))

    def grade(self, task, record, reviews=None):
        return retain_semantic_review(task, record, super().grade(task, record, reviews))

    def review_template(self, task, record):
        form = super().review_template(task, record)
        if (record.get('user_simulator', {}).get('implementation') == VERSION
                and record['termination'] != 'infrastructure_error'):
            for key, check in self.checker(task, record).items():
                if check.get('semantic_review_rule'):
                    form['required_checks'][key] = check['semantic_review_rule']
        return form

    def validate_agent(self, spec):
        if spec.get("type") == "reference":
            return
        return super().validate_agent(spec)

    def reference(self, task):
        return _EngineeringControl(self.root)

    def execution_key(self, task):
        # The subset does not create a new underlying case or benchmark version.
        if task["domain_context"]["pilot_family"] in {"ES2", "ET6"}:
            return "sarj-agent500-ar", task["task_id"]
        return super().execution_key(task)

    def validate(self):
        def make_validation_user(task, state):
            if task["domain"] == "education":
                return EducationUser(task["user_simulator"], state, public_request=task["agent_input"]["user_request"])
            return SourceUser(task["user_simulator"])

        probe = EvaluationPack(self.root, self.manifest, manifest_ref=self.manifest_ref,
            bindings={"handler_factory": handler, "domains": {"education", "healthcare"},
                      "simulator_factory": make_validation_user}, _tasks=self._tasks)
        return {**probe.validate(), "human_validation": "pending"}


def register(registry, root):
    root = Path(root).resolve()
    manifest = json.loads(read_asset(root, CORE_MANIFEST).read_text())
    source = EvaluationPack(root, manifest, manifest_ref=CORE_MANIFEST)
    by_id = {task["task_id"]: task for task in source.tasks()}
    ids = json.loads(read_asset(root, SELECTION).read_text())["task_ids"]
    selected = [by_id[task_id] for task_id in ids]
    if len(set(ids)) != 200 or Counter(task["domain"] for task in selected) != {"education": 100, "healthcare": 100}:
        raise ValueError("The current domain200 selection requires 100 unique tasks per domain")
    pack = ConversationalCorePack(root, {**manifest, "pack_id": PACK_ID}, manifest_ref=CORE_MANIFEST,
        checker=checks, _tasks=selected)
    pack.configure_user({"mode": "scripted"})
    registry.register(pack)
