"""100 government tasks, two tool languages, one existing shared lifecycle."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from integrations.team_engine.bridge import TeamPack, TeamSession, Worker, public_projection
from runtime.replay import ReplayAgent
from runtime.adapters import ModelAgent


class GovernmentSession(TeamSession):
    backend_id = 'sarj-government-100-native-v1'

    def __init__(self, pack, task):
        self.contexts = []
        super().__init__(pack, task)

    def model_context_epoch(self):
        return self.status['model_context_epoch']

    def public_view(self):
        native = deepcopy(self.status['public_view'])
        if self.model_context_epoch() > 1:
            native['agent_input'] = {'user_request':self.status['session_request']}
            native['messages'] = native['messages'][self.status['message_offset']:]
        view = public_projection(native, self.native_to_caller)
        if not self.contexts or self.contexts[-1]['epoch'] != self.model_context_epoch():
            self.contexts.append({'epoch':self.model_context_epoch(),
                                 'decision':len(self.attempts)+1, 'public_view':deepcopy(view)})
        return view

    def retain_agent_evidence(self, agent):
        kind = ('authored_reference' if isinstance(agent, ReplayAgent) else
                'inspect_model' if isinstance(agent, ModelAgent) else 'unsupported_adapter')
        calls = getattr(agent, 'calls', []) if kind == 'inspect_model' else []
        contexts = deepcopy(self.contexts)
        for context in contexts:
            number = context['decision']
            if kind == 'inspect_model' and 0 < number <= len(calls):
                context['model_request'] = deepcopy(calls[number-1].get('request'))
        self.worker.request(op='retain_context', evidence={'kind':kind,'contexts':contexts})

    def record(self):
        result = super().record()
        result['runtime_version'] = self.backend_id+'@'+self.native_ref
        result['condition'] = deepcopy(result['team_record']['condition'])
        result['session_boundaries'] = deepcopy(result['team_record']['session_boundaries'])
        result['notice'] = 'The legacy team_record key contains the complete native government trace. Saved files are retained under runs/government-artifacts/<artifact_episode>; no files are reconstructed for grading.'
        return result


class GovernmentPack(TeamPack):
    expected_task_count = 100
    supported_user_modes = frozenset({'scripted'})

    def __init__(self, root, manifest, source, language):
        super().__init__(root, manifest)
        self.source, self.language = source, language
        self.native_ref = source['git_tree']

    def configure_user(self, settings):
        if settings != {'mode':'scripted'}:
            raise ValueError('Government tasks retain their authored updates and finite clarification tools')
        self.user_settings = dict(settings)

    def worker(self, **options):
        options['request_timeout'] = max(180, options.get('request_timeout', 180))
        return Worker(self.root, source_ref=self.native_ref,
            worker_script=Path(__file__).with_name('worker.py'),
            worker_arguments=('--tool-language',self.language),
            artifact_subdirectory='government-artifacts', **options)

    def validate(self):
        result = super().validate()
        prefix = self.root/self.source['source_prefix']
        actual = {p.relative_to(prefix).as_posix() for p in prefix.rglob('*')
                  if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}
        if actual != set(self.source['files']):
            raise ValueError('Government imported source file set changed')
        for name, info in self.source['files'].items():
            path = prefix/name
            if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest() != info['sha256']:
                raise ValueError('Government imported source differs: '+name)
        with self.worker() as worker:
            result.update(worker.request(op='validate'))
        return result

    def provenance(self):
        result = super().provenance()
        result.pop('git_commit')
        return {**result, 'upstream_commit':self.source['upstream_commit'],
                'git_tree':self.native_ref, 'tool_language':self.language,
                'source_manifest_sha256':hashlib.sha256((self.root/'integrations/government_engine/manifest.json').read_bytes()).hexdigest()}

    def open_session(self, task):
        return GovernmentSession(self, task)

    def reference(self, task):
        with self.worker() as worker:
            native = worker.request(op='reference',task_id=task['task_id'])
        actions = []
        for event in native['trace']:
            if event['actor'] != 'agent':
                continue
            kind, payload = event['kind'],event['payload']
            if kind == 'tool_call':
                actions.append({'type':kind, **{k:deepcopy(payload[k]) for k in ('name','arguments','call_id')}})
            elif kind in {'final','assistant_message'}:
                actions.append({'type':kind,'content':payload['content']})
            elif kind == 'ask_user':
                actions.append({'type':kind,'question':payload['question']})
        return ReplayAgent(actions)

    def grade(self, task, record, reviews=None):
        if task not in self.tasks() or record.get('task_id') != task['task_id']:
            raise ValueError('Grade only the selected registered government task')
        result = super().grade(task, record, reviews)
        result['family'] = task.get('construction',{}).get('family_id','government')
        result['condition'] = deepcopy(record['condition'])
        return result


def register(registry, root):
    root = Path(root).resolve()
    source = json.loads((root/'integrations/government_engine/manifest.json').read_text())
    for language in ('ar','en'):
        manifest = {'schema_version':'sarj-pack-v1','pack_id':'government-100-tools-'+language,
            'pack_version':source['git_tree']+':tools-'+language,
            'status':'development_benchmark','human_validation':'pending',
            'required_capabilities':['text','json_actions','sequential']}
        registry.register(GovernmentPack(root,manifest,source,language))
