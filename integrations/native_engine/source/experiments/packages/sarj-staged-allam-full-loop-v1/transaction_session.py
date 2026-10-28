"""Original runtime/controller construction with the tested private API recorder."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SNAPSHOT = ROOT / 'snapshot'
sys.path.insert(0, str(SNAPSHOT))
from runtime.catalog import get_profile, list_profiles
from runtime.runner import load_trial
from runtime.semantic_interpreter import DEFAULT_MODEL, OpenAIInterpreter
from runtime.package_openai_interpreter import OpenAIPackageInterpreter
from runtime.types import SimulatorError
from recording_transport import RecordedResponseReader

TASK_ID = 'ISL-TA-001-ar'


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def verify_sources():
    provenance = json.loads((ROOT / 'PROVENANCE.json').read_text())
    for item in provenance['files']:
        path = (ROOT / item['path']).resolve()
        if not path.is_relative_to(ROOT) or hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
            raise ValueError('Frozen source differs: ' + item['path'])
    manifest = ROOT / 'MANIFEST.json'
    if manifest.exists():
        for name, digest in json.loads(manifest.read_text()).items():
            path = (ROOT / name).resolve()
            if not path.is_relative_to(ROOT) or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError('Package file differs: ' + name)
    for name, module in list(sys.modules.items()):
        if name == 'runtime' or name.startswith('runtime.') or name == 'evaluation' or name.startswith('evaluation.') or name == 'domains' or name.startswith('domains.'):
            source = getattr(module, '__file__', None)
            if source and not Path(source).resolve().is_relative_to(SNAPSHOT):
                raise ValueError('Unexpected imported source: ' + name)
    return provenance


def load_case(task_id=TASK_ID):
    verify_sources()
    task = get_profile(task_id)['task']
    policy = (SNAPSHOT / task['environment']['policy_ref']).read_text(encoding='utf-8')
    tools = json.loads((SNAPSHOT / task['environment']['tools_ref']).read_text(encoding='utf-8'))
    allowed = task['environment'].get('allowed_tools', [tool['name'] for tool in tools])
    offered = {tool['name']: tool for tool in tools}
    return {'task_id': task_id, 'agent_input': deepcopy(task['agent_input']),
            'policy_text': policy, 'tools': [deepcopy(offered[name]) for name in allowed],
            'protocol': deepcopy(task['protocol'])}


class RecordingInterpreter:
    def __init__(self, output_dir, *, api_key=None, reader_factory=RecordedResponseReader,
                 package_profile=True):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=False)
        self.reader_factory = reader_factory
        self._reader_index = 0
        adapter_class = OpenAIPackageInterpreter if package_profile else OpenAIInterpreter
        self.adapter = adapter_class(model=DEFAULT_MODEL, timeout_seconds=45,
                                     api_key=api_key, response_reader=self._read)

    def _read(self, request, timeout):
        self._reader_index += 1
        return self.reader_factory(self.output_dir / f'call-{self._reader_index:03d}')(request, timeout)

    def interpret(self, messages):
        save(self.output_dir / f'input-dialogue-{len(self.adapter.call_log)+1:03d}.json', messages)
        try:
            decision = self.adapter.interpret(deepcopy(messages))
            if self.adapter.metadata()['returned_models'] != [DEFAULT_MODEL]:
                raise SimulatorError('Interpreter model differs from the requested pinned model')
            return decision
        finally:
            save(self.output_dir / 'audit.json', self.adapter.call_log)
            save(self.output_dir / 'usage.json', self.adapter.usage)
            save(self.output_dir / 'metadata.json', self.adapter.metadata())

    @property
    def usage(self):
        return self.adapter.usage

    @property
    def call_log(self):
        return self.adapter.call_log

    def metadata(self):
        return self.adapter.metadata()


def make_trial(task_id, output_dir, *, api_key=None, reader_factory=RecordedResponseReader, monotonic=None):
    load_case(task_id)
    profile = get_profile(task_id)
    task = profile['task']
    private = Path(output_dir) / 'private'
    private.mkdir(parents=True, exist_ok=True)
    save(private / 'original_task.json', task)
    mode = task.get('user_simulator', {}).get('mode', 'none')
    interpreter = None
    if mode == 'hybrid':
        interpreter = RecordingInterpreter(private / 'interpreter', api_key=api_key,
                                          reader_factory=reader_factory,
                                          package_profile=profile['package'] is not None)
    clock = {} if monotonic is None else {'monotonic': monotonic}
    return load_trial(task_id, interpreter=interpreter, simulator_mode=mode, **clock)
