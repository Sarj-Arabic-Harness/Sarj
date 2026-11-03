"""Isolated actual file operations for a local preparation packet.

No government action, invented source or semantic answer check occurs here.
The private mirror binds mutable runtime metadata to actual immutable files.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from . import source_data

RECEIPT_FIELDS = ('packet_id', 'revision', 'checklist_path', 'manifest_path',
                  'attachment_ids', 'checklist_sha256')


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2,
                       allow_nan=False) + '\n').encode('utf-8')


def receipt_for(packet):
    return {key: deepcopy(packet[key]) for key in RECEIPT_FIELDS}


def manifest_for(packet):
    return {**receipt_for(packet), 'attachments': deepcopy(packet['attachments'])}


class PacketWorkspace:
    """One trial's file store; never reused between model conditions or replay."""
    def __init__(self):
        self._temporary = tempfile.TemporaryDirectory(prefix='sarj-lb-identity-')
        self.root = Path(self._temporary.name)
        self._state = source_data.trusted_database()
        self._schemas = {tool['name']: tool for tool in json.loads(
            source_data.TOOLS_PATH.read_text(encoding='utf-8'))}
        self._closed = False

    def close(self):
        self._temporary.cleanup()
        self._closed = True

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def _actual_files(self):
        if self._closed or not self.root.is_dir():
            raise RuntimeError('Local packet workspace is unavailable')
        found = {}
        for path in self.root.rglob('*'):
            if path.is_symlink():
                raise RuntimeError('Local workspace contains an unexpected symlink')
            if path.is_file():
                found[path.relative_to(self.root).as_posix()] = path.read_bytes()
        return found

    def verify_files(self):
        """Validate existing bytes, never recreate a missing claimed artifact."""
        actual = self._actual_files()
        expected = {}
        for artifact in self._state['workspace']['attachments']:
            relative = artifact['relative_path']
            data = actual.get(relative)
            if data is None or len(data) != artifact['bytes'] or sha256(data) != artifact['sha256']:
                raise RuntimeError('Imported original file is missing or changed')
            expected[relative] = data
        for packet in self._state['workspace']['packet_revisions']:
            checklist = packet['checklist_text'].encode('utf-8')
            if sha256(checklist) != packet['checklist_sha256']:
                raise RuntimeError('Packet metadata and text digest disagree')
            expected[packet['checklist_path']] = checklist
            expected[packet['manifest_path']] = json_bytes(manifest_for(packet))
        if actual != expected:
            raise RuntimeError('Actual packet files differ from committed workspace metadata')
        return actual

    def _verify_state(self, state):
        if state != self._state:
            raise RuntimeError('Workspace state differs from actual committed operations')
        # Source integrity remains infrastructure, including on writes/readbacks.
        source_data.trusted_sources()
        self.verify_files()

    def __call__(self, state, name, arguments):
        if not isinstance(name, str) or name not in self._schemas:
            raise ToolError('UNKNOWN_TOOL', 'This tool is not offered; no state change.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS',
                            'Arguments must match the documented fields, types and limits; no state change.')
        self._verify_state(state)
        if name == 'list_source_documents':
            return ToolResult(source_data.source_catalog())
        if name == 'read_source_document':
            return ToolResult(source_data.read_source_document(arguments['source_id']))
        if name == 'read_packet':
            workspace = self._state['workspace']
            packet = workspace['packet_revisions'][-1] if workspace['current_revision'] else None
            return ToolResult({'revision': workspace['current_revision'], 'packet': deepcopy(packet)})
        if name == 'import_source_file':
            return self._import(state, arguments['file_id'])
        if name == 'save_packet':
            return self._save(state, arguments['checklist_text'], arguments['attachment_ids'])
        raise RuntimeError('Declared tool has no implementation')

    def _import(self, state, file_id):
        metadata, source_path = source_data.source_file(file_id)
        for artifact in self._state['workspace']['attachments']:
            if artifact['source_file_id'] == file_id:
                return ToolResult({'artifact': deepcopy(artifact), 'created': False})
        data = source_path.read_bytes()
        if len(data) != metadata['bytes'] or sha256(data) != metadata['sha256']:
            raise RuntimeError('Original PDF changed during import')
        identifier = 'attachment-' + str(len(self._state['workspace']['attachments']) + 1)
        relative = 'attachments/' + identifier + '.pdf'
        destination = self.root / relative
        destination.parent.mkdir(exist_ok=True)
        # Exclusive creation rejects any unexpected existing target; no overwrite.
        created = False
        try:
            with destination.open('xb') as handle:
                created = True
                handle.write(data)
        except Exception:
            # A partial new file is not committed. Existing files were rejected
            # by verify_files before reaching this branch and are never deleted.
            if created and destination.is_file():
                destination.unlink()
            raise
        artifact = {'id': identifier, 'source_file_id': file_id,
                    'title': metadata['title'], 'media_type': metadata['media_type'],
                    'bytes': len(data), 'sha256': sha256(data), 'relative_path': relative}
        self._state['workspace']['attachments'].append(artifact)
        state.clear()
        state.update(deepcopy(self._state))
        return ToolResult({'artifact': deepcopy(artifact), 'created': True}, committed=True)

    def _save(self, state, checklist_text, attachment_ids):
        available = {a['id']: a for a in self._state['workspace']['attachments']}
        if any(identifier not in available for identifier in attachment_ids):
            raise ToolError('NOT_FOUND',
                            'No retained source, importable file or existing local attachment has the requested identifier; no state change.')
        revision = self._state['workspace']['current_revision'] + 1
        relative = 'packet/revision-' + str(revision)
        receipt = {'packet_id': 'packet-1', 'revision': revision,
                   'checklist_path': relative + '/checklist.md',
                   'manifest_path': relative + '/manifest.json',
                   'attachment_ids': deepcopy(attachment_ids),
                   'checklist_sha256': sha256(checklist_text.encode('utf-8'))}
        packet = {**receipt, 'checklist_text': checklist_text,
                  'attachments': [deepcopy(available[i]) for i in attachment_ids]}
        target = self.root / relative
        target.parent.mkdir(exist_ok=True)
        if target.exists():
            raise RuntimeError('Immutable packet revision already exists')
        # Stage outside the workspace, then publish the complete immutable pair.
        # No metadata commit occurs if writing or moving the directory fails.
        with tempfile.TemporaryDirectory(prefix='sarj-lb-packet-stage-', dir=self.root.parent) as stage:
            staged = Path(stage) / 'revision'
            staged.mkdir()
            (staged / 'checklist.md').write_bytes(checklist_text.encode('utf-8'))
            (staged / 'manifest.json').write_bytes(json_bytes(manifest_for(packet)))
            staged.rename(target)
        self._state['workspace']['packet_revisions'].append(packet)
        self._state['workspace']['current_revision'] = revision
        state.clear()
        state.update(deepcopy(self._state))
        return ToolResult(deepcopy(receipt), committed=True)

    def export_artifacts(self, destination):
        """Copy existing validated files for a frozen episode; no repair/fallback."""
        actual = self.verify_files()
        destination = Path(destination)
        if destination.exists():
            raise RuntimeError('Artifact export destination must be new')
        destination.mkdir(parents=True)
        try:
            for relative, data in actual.items():
                target = destination / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                # Copy from existing workspace, not from source catalogue.
                shutil.copyfile(self.root / relative, target)
                if target.read_bytes() != data:
                    raise RuntimeError('Actual exported file differs from committed workspace bytes')
        except Exception:
            shutil.rmtree(destination)
            raise
        return {'root': destination.name,
                'sha256': {path: sha256(actual[path]) for path in sorted(actual)},
                'bytes': {path: len(actual[path]) for path in sorted(actual)}}
