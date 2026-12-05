"""100 government tasks, two tool languages, one existing shared lifecycle."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import tempfile

from integrations.team_engine.bridge import TeamPack, TeamSession, Worker, public_projection
from runtime.replay import ReplayAgent
from runtime.standalone import StandaloneAgent
from runtime.adapters import ModelAgent, CommandAgent


def verified_source(root, manifest):
    """Verify the retained import directly; execution never requires Git objects."""
    root = Path(root).resolve(strict=True)
    prefix = root / manifest['source_prefix']
    if prefix.is_symlink() or not prefix.resolve(strict=True).is_relative_to(root):
        raise ValueError('Unsafe government source directory')
    actual = {p.relative_to(prefix).as_posix() for p in prefix.rglob('*')
              if p.is_file() and '__pycache__' not in p.parts and p.suffix not in {'.pyc','.pyo'}}
    if actual != set(manifest['files']):
        raise ValueError('Government imported source file set changed')
    for name, info in manifest['files'].items():
        path = prefix/name
        if (path.is_symlink() or not path.resolve().is_relative_to(prefix.resolve())
                or hashlib.sha256(path.read_bytes()).hexdigest() != info['sha256']):
            raise ValueError('Government imported source differs: '+name)
    return prefix


class PortableGovernmentWorker(Worker):
    """Use the current government backend with hash-verified local source."""
    def __init__(self, root, source_root, source_manifest, *, language, request_timeout=180):
        self.request_timeout = request_timeout
        source = verified_source(source_root, source_manifest)
        self.temp = tempfile.TemporaryDirectory(prefix='sarj-government-worker-')
        artifacts = Path(root).resolve()/'runs/government-artifacts'
        artifacts.mkdir(parents=True, exist_ok=True)
        try:
            self.agent = CommandAgent([sys.executable, '-u', str(Path(__file__).with_name('worker.py')),
                '--root', str(source), '--artifact-root', str(artifacts), '--tool-language', language],
                cwd=source, stderr_path=Path(self.temp.name)/'stderr.txt', request_timeout=request_timeout)
        except Exception:
            self.temp.cleanup()
            raise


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
                'standalone_jsonl' if isinstance(agent, StandaloneAgent) else
                'inspect_model' if isinstance(agent, ModelAgent) else 'unsupported_adapter')
        calls = getattr(agent, 'calls', []) if kind in {'inspect_model', 'standalone_jsonl'} else []
        contexts = deepcopy(self.contexts)
        for context in contexts:
            number = context['decision']
            if 0 < number <= len(calls):
                call = calls[number-1]
                context['model_request'] = deepcopy(call.get('request'))
                if kind == 'standalone_jsonl':
                    context['model_api'] = (call.get('model_api') or {}).get('adapter')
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

    def __init__(self, root, manifest, source, language, *, source_root=None):
        super().__init__(root, manifest)
        self.source, self.language = source, language
        self.source_root = Path(source_root or root).resolve()
        self.native_ref = source['git_tree']

    def configure_user(self, settings):
        if settings != {'mode':'scripted'}:
            raise ValueError('Government tasks retain their authored updates and finite clarification tools')
        self.user_settings = dict(settings)

    def worker(self, **options):
        options['request_timeout'] = max(180, options.get('request_timeout', 180))
        return PortableGovernmentWorker(self.root, self.source_root, self.source,
            language=self.language, **options)

    def validate(self):
        result = super().validate()
        verified_source(self.source_root, self.source)
        with self.worker() as worker:
            native = worker.request(op='validate')
        # A subset wrapper validates against the complete trusted source, but
        # its reported task count remains the selected execution population.
        result.update(source_tasks=native.pop('tasks'), **native)
        return result

    def provenance(self):
        verified_source(self.source_root, self.source)
        prefix = self.source['source_prefix']
        files = {prefix+'/'+name: info['sha256'] for name,info in self.source['files'].items()}
        return {'pack_id':self.id, 'upstream_commit':self.source['upstream_commit'],
                'git_tree':self.native_ref, 'tool_language':self.language,
                'files':files, 'manifest':deepcopy(self.manifest),
                'engine':'original isolated government engine; hash-verified retained source',
                'source_manifest_sha256':hashlib.sha256((self.source_root/'integrations/government_engine/manifest.json').read_bytes()).hexdigest()}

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
