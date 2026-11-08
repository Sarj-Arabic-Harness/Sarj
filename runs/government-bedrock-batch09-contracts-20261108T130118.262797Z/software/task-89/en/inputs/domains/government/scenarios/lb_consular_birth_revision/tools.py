"""Verified source reads and one isolated, idempotent local guide revision store."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

from runtime import document_tools
from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from . import full_corpus

PACKAGE = Path(__file__).resolve().parent
TOOLS_PATH = PACKAGE / 'tools.json'
DB_PATH = PACKAGE / 'db.json'
DOCUMENT_CATALOG_PATH = PACKAGE / 'document_catalog.json'
TOOL_NAMES = document_tools.TOOL_NAMES | {'save_guide', 'read_guide'}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def trusted_corpus():
    return full_corpus.load_verified_corpus()


def trusted_database():
    actual = json.loads(DB_PATH.read_text())
    if actual != {'revision': 0, 'versions': []}:
        raise RuntimeError('Initial local guide workspace differs')
    document_tools.trusted_database(trusted_corpus, DOCUMENT_CATALOG_PATH)
    return deepcopy(actual)


SECTION_TITLES = {'requirements': 'المستندات المطلوبة', 'route': 'مسار المعاملة', 'followup': 'المتابعة وتصحيح النواقص', 'limits': 'حدود المعلومات وما يحتاج إلى تحقق'}

def render_guide(sections):
    return '\n\n'.join('## ' + title + '\n\n' + sections[key]
                        for key, title in SECTION_TITLES.items()) + '\n'

def receipt(version):
    return {'status': 'saved', **{key: deepcopy(version[key]) for key in
            ('revision', 'request_id', 'guide_path', 'sha256')}}


class GuideWorkspace:
    def __init__(self):
        self._temporary = tempfile.TemporaryDirectory(prefix='sarj-consular-birth-')
        self.root = Path(self._temporary.name)
        self._state = trusted_database()
        self._schemas = {tool['name']: tool for tool in json.loads(TOOLS_PATH.read_text())}
        self._closed = False

    def close(self):
        self._temporary.cleanup()
        self._closed = True

    def verify_files(self):
        if self._closed or not self.root.is_dir():
            raise RuntimeError('Local guide workspace is unavailable')
        actual = {}
        for path in self.root.rglob('*'):
            if path.is_symlink():
                raise RuntimeError('Unexpected symlink in guide workspace')
            if path.is_file():
                actual[path.relative_to(self.root).as_posix()] = path.read_bytes()
            elif not path.is_dir():
                raise RuntimeError('Unexpected nonregular guide artifact')
        expected = {v['guide_path']: v['guide_text'].encode('utf-8')
                    for v in self._state['versions']}
        if actual != expected:
            raise RuntimeError('Actual guide files differ; missing files are never reconstructed')
        return actual

    def __call__(self, state, name, arguments):
        if not isinstance(name, str) or name not in self._schemas:
            raise ToolError('UNKNOWN_TOOL', 'This tool is not offered.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS', 'Invalid arguments.')
        if state != self._state:
            raise RuntimeError('Local state differs from actual committed guide operations')
        trusted_corpus()
        self.verify_files()
        if name in document_tools.TOOL_NAMES:
            catalog = document_tools.trusted_database(trusted_corpus, DOCUMENT_CATALOG_PATH)
            return document_tools.execute(catalog, name, arguments, corpus_loader=trusted_corpus,
                                          db_path=DOCUMENT_CATALOG_PATH, tools_path=TOOLS_PATH)
        if name == 'read_guide':
            latest = self._state['versions'][-1] if self._state['versions'] else None
            return ToolResult({'revision': self._state['revision'], 'guide': deepcopy(latest)})
        sections = arguments['sections']
        if (any(not value.strip() for value in sections.values()) or
                sum(map(len, sections.values())) > 12000 or not arguments['request_id'].strip()):
            raise ToolError('INVALID_ARGUMENTS', 'Text and operation key must not be blank.')
        # Resolve prior operation identity BEFORE checking the current revision:
        # a retry remains safe even after a newer, distinct edit was committed.
        prior = next((v for v in self._state['versions']
                      if v['request_id'] == arguments['request_id']), None)
        if prior is not None:
            if any(prior[key] != arguments[key] for key in arguments):
                raise ToolError('CONFLICT', 'This key belongs to different arguments.')
            return ToolResult(receipt(prior))
        if arguments['expected_revision'] != self._state['revision']:
            raise ToolError('CONFLICT', 'The expected revision is stale.')
        revision = self._state['revision'] + 1
        relative = 'guide/revision-' + str(revision) + '/guide.md'
        guide_text = render_guide(sections)
        raw = guide_text.encode('utf-8')
        version = {**deepcopy(arguments), 'guide_text': guide_text, 'revision': revision,
                   'guide_path': relative, 'sha256': digest(raw)}
        parent = self.root / 'guide'
        parent.mkdir(exist_ok=True)
        # Create complete bytes under a temporary name and atomically publish.
        pending = Path(tempfile.mkdtemp(prefix='.pending-', dir=parent))
        destination = self.root / relative
        try:
            (pending / 'guide.md').write_bytes(raw)
            pending.rename(destination.parent)
        except Exception:
            if pending.exists():
                shutil.rmtree(pending)
            raise
        self._state['versions'].append(version)
        self._state['revision'] = revision
        state.clear()
        state.update(deepcopy(self._state))
        return ToolResult(receipt(version), committed=True)

    def export_artifacts(self, destination):
        files = self.verify_files()
        destination = Path(destination)
        if destination.exists() or destination.is_symlink():
            raise RuntimeError('Artifact export must use a new directory')
        destination.mkdir(parents=True)
        hashes, sizes = {}, {}
        for relative, raw in sorted(files.items()):
            target = destination / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as stream:
                stream.write(raw)
            if target.read_bytes() != raw:
                raise RuntimeError('Actual artifact export differs')
            hashes[relative], sizes[relative] = digest(raw), len(raw)
        return {'root': 'artifacts', 'sha256': hashes, 'bytes': sizes}


def create_handler():
    return GuideWorkspace()
