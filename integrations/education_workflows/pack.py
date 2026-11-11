"""One 500-case core pack: existing clinical backend + education workspaces."""
import json
from pathlib import Path
from runtime.adapters import InspectTransport
from runtime.packs import EvaluationPack
from runtime.runner import LocalTrial
from integrations.capabilities.pack import CapabilityPack, CapabilityTrial, CapabilityHandler, capability_checks
from integrations.education_workflows.environment import EducationHandler
from integrations.education_workflows.grading import check as education_checks
from integrations.education_workflows.user import EducationUser
from integrations.interactive500.user import SourceUser

EDUCATION = {'ES2', 'ET6'}


def handler(task, state):
    return (EducationHandler if task['domain_context']['pilot_family'] in EDUCATION else CapabilityHandler)(task, state)


def checks(task, record):
    return (education_checks if task['domain_context']['pilot_family'] in EDUCATION else capability_checks)(task, record)


class CorePack(CapabilityPack):
    def configure_user(self, settings):
        super().configure_user(settings)
        self.bindings['handler_factory'] = handler

    def make_user(self, task, state):
        if task['domain_context']['pilot_family'] not in EDUCATION:
            return super().make_user(task, state)
        settings = self.user_settings
        transport = None
        if settings['mode'] == 'hybrid':
            factory = self.user_transport_factory
            transport = factory() if factory else InspectTransport(settings['model'], base_url=settings.get('base_url'),
                generation={'max_tokens': settings.get('max_output_tokens', 512), 'temperature': 0})
        return EducationUser(task['user_simulator'], state, mode=settings['mode'], transport=transport,
                             public_request=task['agent_input']['user_request'],
                             request_timeout=settings.get('request_timeout', 30))

    def open_session(self, task):
        if task['domain_context']['pilot_family'] not in EDUCATION:
            return super().open_session(task)
        session = self.prepare_session(LocalTrial(task, self.root, bindings=self.bindings))
        session.context['capability_control'] = {'failure_issued': False}
        session.public_protocol['action_schemas']['ask_user']['properties']['proposal'] = {
            'type': 'object', 'additionalProperties': False,
            'properties': {'operation': {'const': 'publish_education_artifact'},
                           **{k: {'type': 'string', 'minLength': 1} for k in ('workspace_id', 'draft_id', 'content_sha256')}},
            'required': ['operation', 'workspace_id', 'draft_id', 'content_sha256']}
        return session

    def validate(self):
        def user(t, s):
            cls = EducationUser if t['domain_context']['pilot_family'] in EDUCATION else SourceUser
            return cls(t['user_simulator'], s, public_request=t['agent_input']['user_request']) if cls is EducationUser else cls(t['user_simulator'])
        probe = EvaluationPack(self.root, self.manifest, manifest_ref=self.manifest_ref,
            bindings={'handler_factory': handler, 'domains': {'education', 'healthcare'}, 'simulator_factory': user})
        return {**probe.validate(), 'human_validation': 'pending'}

    def execution_key(self, task):
        # Workflow education and conversation source versions have different
        # execution contracts; their shared underlying IDs remain linked.
        return (self.id, task['task_id']) if task['domain_context']['pilot_family'] in EDUCATION else super().execution_key(task)


def register(registry, root):
    root = Path(root).resolve(); ref = 'packs/agent500/ar/manifest.json'
    pack = CorePack(root, json.loads((root / ref).read_text()), checker=checks, manifest_ref=ref)
    pack.configure_user({'mode': 'scripted'}); registry.register(pack)
