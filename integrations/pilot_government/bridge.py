"""The unchanged 20-task pilot selection over main's portable government engine."""
from copy import deepcopy
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

from integrations.government_engine.bridge import (GovernmentPack as MainGovernmentPack,
    GovernmentSession as MainGovernmentSession, verified_source)
from integrations.government_engine.session_checks import metadata as evidence_metadata

COMMIT = "34a6f25985af66866f0b149e1a8eff55c12c41da"
PACK_ID = "sarj-pilot-government-ar"
HERE = Path(__file__).resolve().parent
SOURCE_ROOT = HERE.parents[1]
SOURCE_REF = "integrations/government_engine/manifest.json"


def dependency_status(*, browser=False):
    """Fail before a model runs: native optional imports can resemble tool errors."""
    from importlib.metadata import version, PackageNotFoundError
    expected = {"openpyxl": "3.1.5", "lxml": "6.1.1", "PyMuPDF": "1.26.6", "playwright": "1.56.0"}
    installed = {}
    for name, pinned in expected.items():
        try:
            installed[name] = version(name)
        except PackageNotFoundError:
            raise ValueError("Government dependency missing: " + name + "; install the pilot government requirements") from None
        if installed[name] != pinned:
            raise ValueError("Government dependency version mismatch: " + name + " requires " + pinned)
    if browser:
        executable = os.environ.get("SARJ_CHROMIUM_PATH")
        if not executable:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as api:
                executable = api.chromium.executable_path
        if not Path(executable).is_file():
            raise ValueError("Government Chromium is missing; install Playwright Chromium or set SARJ_CHROMIUM_PATH")
        installed["chromium_path"] = executable
        completed = subprocess.run([executable, "--version"], capture_output=True, text=True, check=True, timeout=10)
        match = re.search(r"\b\d+\.\d+\.\d+\.\d+\b", completed.stdout)
        if not match:
            raise ValueError("Cannot identify the installed Chromium version")
        installed["chromium_version"] = match.group(0)
    return installed


@contextmanager
def task_dependencies(task):
    """Resolve browser configuration before starting any task worker.

    Reference generation, sessions and grading each start a native worker.
    Grading replays browser actions, so all three must inherit the verified
    executable. Restore the host setting afterward to keep tasks isolated.
    """
    browser = any(name.startswith('browser_') for name in task['environment']['allowed_tools'])
    dependencies = dependency_status(browser=browser)
    previous = os.environ.get('SARJ_CHROMIUM_PATH')
    if browser:
        os.environ['SARJ_CHROMIUM_PATH'] = dependencies['chromium_path']
    try:
        yield
    finally:
        if browser:
            if previous is None:
                os.environ.pop('SARJ_CHROMIUM_PATH', None)
            else:
                os.environ['SARJ_CHROMIUM_PATH'] = previous



def source_manifest():
    return json.loads((HERE/'source_manifest.json').read_text(encoding='utf-8'))


def verify_source():
    selected = source_manifest()
    raw = (SOURCE_ROOT/SOURCE_REF).read_bytes()
    if hashlib.sha256(raw).hexdigest() != selected['source_manifest_sha256']:
        raise ValueError('Government source manifest differs from selected revision')
    source = json.loads(raw)
    if source['upstream_commit'] != COMMIT or selected['source_commit'] != COMMIT:
        raise ValueError('Unexpected government source revision')
    prefix = verified_source(SOURCE_ROOT, source)
    ids = [entry['task_id'] for entry in selected['selection']]
    if len(ids) != 20 or len(set(ids)) != 20:
        raise ValueError('Government pilot requires exactly 20 unique task IDs')
    for entry in selected['selection']:
        path = prefix/entry['path']/'task.json'
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry['task_sha256']:
            raise ValueError('Selected government task changed: '+entry['task_id'])
    return selected


class GovernmentSession(MainGovernmentSession):
    def __init__(self, pack, task):
        with task_dependencies(task):
            super().__init__(pack, task)


class GovernmentPack(MainGovernmentPack):
    expected_task_count = 20
    uses_user_simulator = False

    def __init__(self, root, manifest):
        self.selection = verify_source()
        source = json.loads((SOURCE_ROOT/SOURCE_REF).read_text())
        super().__init__(root, manifest, source, 'ar', source_root=SOURCE_ROOT)

    def include_task(self, task):
        return task['task_id'] in {entry['task_id'] for entry in self.selection['selection']}

    def tasks(self):
        if not self._tasks:
            tasks = super().tasks()
            for task in tasks:
                for key in ('policy_ref','tools_ref','db_ref'):
                    task['environment'][key] = self.source['source_prefix']+'/'+task['environment'][key]
            self._tasks = tasks
        return deepcopy(self._tasks)

    def execution_key(self, task):
        return 'government-100-tools-ar', task['task_id']

    def validate(self):
        verify_source()
        result = super().validate()
        result['dependencies'] = dependency_status(browser=True)
        return result

    def validate_agent(self, settings):
        if settings.get('type') not in {'inspect','reference'}:
            raise ValueError('Government pilot requires Inspect request evidence or an authored reference control')

    def open_session(self, task):
        return GovernmentSession(self, task)

    def reference(self, task):
        with task_dependencies(task):
            return super().reference(task)

    def grade(self, task, record, reviews=None):
        with task_dependencies(task):
            return super().grade(task, record, reviews)

    def retain_artifacts(self, record, folder):
        """Copy actual outputs and context sidecars; never replay any task action."""
        native = record.get('team_record', {})
        name = native.get('artifact_episode')
        if name is None:
            return {'format':'sarj-retained-native-artifacts-v1', 'available':False,
                    'reason':'No native episode was retained', 'files':{}}
        if not isinstance(name,str) or not re.fullmatch(r'[a-f0-9-]{36}',name):
            raise ValueError('Invalid government artifact episode')
        base = self.root.resolve()/'runs/government-artifacts'
        episode = base/name
        if episode.is_symlink() or episode.resolve().parent != base or not episode.is_dir():
            raise ValueError('Actual government artifact episode is unavailable')
        source = episode/'artifacts'
        if source.is_symlink() or (source.exists() and not source.is_dir()):
            raise ValueError('Unsafe actual government artifact workspace')
        if native.get('artifacts') is not None and not source.is_dir():
            raise ValueError('Actual generated government artifacts are missing')
        folder = Path(folder).resolve()
        folder.mkdir(parents=True, exist_ok=True)
        for name_in_attempt in ('artifacts','native_evidence'):
            destination=folder/name_in_attempt
            if destination.exists() or destination.is_symlink():
                raise ValueError('Refusing to replace retained experiment artifacts')
        files,sizes,evidence_files,evidence_sizes = {},{},{},{}
        with tempfile.TemporaryDirectory(prefix='.government-artifacts-',dir=folder) as temporary:
            staged=Path(temporary)
            for path in sorted(source.rglob('*')) if source.is_dir() else []:
                if path.is_symlink() or not (path.is_file() or path.is_dir()):
                    raise ValueError('Unsafe actual government artifact')
                if not path.is_file():
                    continue
                relative=path.relative_to(source).as_posix()
                raw=path.read_bytes();target=staged/'artifacts'/relative
                target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
                digest=hashlib.sha256(raw).hexdigest()
                if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
                    raise ValueError('Government artifact changed during retention')
                files[relative],sizes[relative]=digest,len(raw)
            # The current grader verifies this actual sidecar. Keep it alongside
            # the native record even for tasks that do not export user files.
            for name_in_episode in ('native_record.json','shared_contexts.json'):
                path=episode/name_in_episode
                if not path.exists():
                    if name_in_episode=='shared_contexts.json' and native.get('shared_context_evidence'):
                        raise ValueError('Actual government context evidence is missing')
                    continue
                if path.is_symlink() or not path.is_file():
                    raise ValueError('Unsafe government evidence file')
                raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
                if name_in_episode=='shared_contexts.json' and digest!=native['shared_context_evidence']['sha256']:
                    raise ValueError('Government context evidence changed before retention')
                target=staged/'native_evidence'/name_in_episode
                target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
                evidence_files[name_in_episode]=digest
                evidence_sizes[name_in_episode]=len(raw)
            for directory in ('artifacts','native_evidence'):
                if (staged/directory).exists():
                    (staged/directory).rename(folder/directory)
        return {'format':'sarj-retained-native-artifacts-v2','available':bool(files or evidence_files),
                'generated_files_available':source.is_dir(),'directory':'.','source_episode':name,
                'files':{**{'artifacts/'+k:v for k,v in files.items()},
                         **{'native_evidence/'+k:v for k,v in evidence_files.items()}},
                'bytes':{**{'artifacts/'+k:v for k,v in sizes.items()},
                         **{'native_evidence/'+k:v for k,v in evidence_sizes.items()}},
                'native_artifact_metadata':deepcopy(native.get('artifacts')),
                'evidence_directory':'native_evidence','evidence_files':evidence_files,
                'context_evidence':deepcopy(native.get('shared_context_evidence')),
                'copy_only':True,'tool_reexecution':False}

    def provenance(self):
        selected = verify_source()
        result = super().provenance()
        dependencies = dependency_status(browser=True)
        dependencies.pop('chromium_path',None)
        result.update(selected_task_ids=[e['task_id'] for e in selected['selection']],
            source_modified=False, dependency_versions=dependencies,
            session_evidence_adapter=evidence_metadata(), selection=selected,
            adapter_files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.glob('*.py')})
        return result


def register(registry, root):
    registry.register(GovernmentPack(Path(root).resolve(), {
        'schema_version':'sarj-pack-v1', 'pack_id':PACK_ID, 'pack_version':COMMIT+':selected20:tools-ar',
        'status':'development_benchmark', 'human_validation':'pending',
        'required_capabilities':['text','json_actions','sequential'],
        'environment_features':['local_files','session_reset']}))
