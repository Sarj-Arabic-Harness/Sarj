"""Task-bound sources over the existing isolated packet-file implementation.

The inherited methods provide byte verification, immutable atomic saves,
export and cleanup. Source-dependent operations bind only the Amman collection;
there is no global rebinding or shared workspace between tasks or trials.
"""
from copy import deepcopy
import json
from pathlib import Path
import tempfile

from domains.government.scenarios.lb_identity_replacement.workspace import (
    PacketWorkspace as _PacketFiles, sha256,
)
from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from . import source_data


class PacketWorkspace(_PacketFiles):
    """One Amman trial's actual local files and trusted metadata mirror."""

    def __init__(self):
        self._temporary = tempfile.TemporaryDirectory(prefix='sarj-amman-packet-')
        self.root = Path(self._temporary.name)
        self._state = source_data.trusted_database()
        self._schemas = {tool['name']: tool for tool in json.loads(
            source_data.TOOLS_PATH.read_text(encoding='utf-8'))}
        self._closed = False

    def _verify_state(self, state):
        if state != self._state:
            raise RuntimeError('Workspace state differs from actual committed operations')
        source_data.trusted_corpus()
        self.verify_files()

    def __call__(self, state, name, arguments):
        if not isinstance(name, str) or name not in self._schemas:
            raise ToolError('UNKNOWN_TOOL', 'This tool is not offered; no state change.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS',
                            'Arguments must match the documented fields, types and limits; no state change.')
        self._verify_state(state)
        if name in {'list_documents', 'search_documents', 'read_document'}:
            return source_data.read_documents(state, name, arguments)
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
        created = False
        try:
            with destination.open('xb') as handle:
                created = True
                handle.write(data)
        except Exception:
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
