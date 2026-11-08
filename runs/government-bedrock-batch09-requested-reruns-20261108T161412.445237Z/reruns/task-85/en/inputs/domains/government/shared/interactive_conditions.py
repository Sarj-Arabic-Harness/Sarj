"""Matched task-local catalogs for opt-in interactive government profiles."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from runtime.types import ConstructionError
from .conditions import digest, validate_catalogs
from .workspace import ROOT

ERROR_CODES = {'INVALID_ARGUMENTS', 'UNKNOWN_TOOL', 'NOT_FOUND', 'CONFLICT'}


class Conditions:
    interface_id = 'government-interactive-workspace'
    def __init__(self, package):
        self.package = Path(package)
        relative = self.package.relative_to(ROOT).as_posix()
        self.refs = {'en': relative+'/tools.json', 'ar': relative+'/tools.ar.json'}

    def read(self, name):
        return json.loads((self.package/name).read_text())

    def _bundle(self, language):
        if language not in self.refs:
            raise ConstructionError('Select ar or en')
        spec, task = self.read('conditions.json'), self.read('task.json')
        if spec['task_id'] != task['task_id'] or spec['interface_id'] != self.interface_id:
            raise ConstructionError('Interactive condition identity mismatch')
        catalogs = validate_catalogs(spec, root=ROOT, expected_refs=self.refs,
            tool_names=set(task['environment']['allowed_tools']), error_codes=ERROR_CODES)
        return spec, catalogs[language]

    def tools_for_condition(self, language):
        return deepcopy(self._bundle(language)[1])

    def error_messages_for(self, language):
        return deepcopy(self._bundle(language)[0]['conditions'][language]['error_messages'])

    def condition_metadata(self, language):
        spec, _ = self._bundle(language)
        return {'id': 'tools-'+language, 'interface_id': spec['interface_id'], 'tool_language': language,
                'error_message_language': language, 'tools_sha256': hashlib.sha256((ROOT/self.refs[language]).read_bytes()).hexdigest(),
                'error_messages_sha256': digest(self.error_messages_for(language)),
                'conditions_sha256': hashlib.sha256((self.package/'conditions.json').read_bytes()).hexdigest(),
                'fixed_languages': deepcopy(spec['fixed_languages'])}

    def task_for_condition(self, language, base_task=None):
        self._bundle(language)
        original = self.read('task.json')
        task = deepcopy(original if base_task is None else base_task)
        if task['task_id'] != original['task_id']:
            raise ConstructionError('Task identity cannot change')
        task['language'].update(tool_descriptions=language, tool_error_messages=language)
        task['environment']['tools_ref'] = self.refs[language]
        return task

    def load_condition_trial(self, language='en', **kwargs):
        from runtime.runner import load_trial
        if 'task_override' in kwargs or 'tool_error_messages' in kwargs:
            raise ConstructionError('Condition overrides are not allowed')
        task = self.task_for_condition(language)
        return load_trial(task['task_id'], task_override=task,
                          tool_error_messages=self.error_messages_for(language), **kwargs)
