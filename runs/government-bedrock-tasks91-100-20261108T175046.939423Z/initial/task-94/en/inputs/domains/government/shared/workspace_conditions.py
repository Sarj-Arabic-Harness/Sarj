"""Matched language conditions for the shared document workspace."""
from copy import deepcopy
import hashlib
from pathlib import Path

from runtime.types import ConstructionError
from .conditions import read_json, digest, validate_catalogs
from .workspace import ROOT, TOOL_NAMES

REFS = {'en':'domains/government/shared/workspace_tools.json',
        'ar':'domains/government/shared/workspace_tools.ar.json'}
ERROR_CODES = {'INVALID_ARGUMENTS','UNKNOWN_TOOL','NOT_FOUND','CONFLICT'}


class Conditions:
    def __init__(self, package):
        self.package = Path(package)

    def _bundle(self, language):
        if language not in REFS:
            raise ConstructionError('Select ar or en explicitly')
        spec = read_json(self.package/'conditions.json')
        task = read_json(self.package/'task.json')
        if spec['task_id'] != task['task_id'] or spec['interface_id'] != 'government-document-workspace':
            raise ConstructionError('Task/condition identity mismatch')
        catalogs = validate_catalogs(spec,root=ROOT,expected_refs=REFS,
                                     tool_names=TOOL_NAMES,error_codes=ERROR_CODES)
        return spec,catalogs[language]

    def tools_for_condition(self, language):
        return deepcopy(self._bundle(language)[1])

    def error_messages_for(self, language):
        return deepcopy(self._bundle(language)[0]['conditions'][language]['error_messages'])

    def condition_metadata(self, language):
        spec,_ = self._bundle(language)
        return {'id':'tools-'+language,'interface_id':spec['interface_id'],'tool_language':language,
                'error_message_language':language,'tools_sha256':hashlib.sha256((ROOT/REFS[language]).read_bytes()).hexdigest(),
                'error_messages_sha256':digest(self.error_messages_for(language)),
                'conditions_sha256':hashlib.sha256((self.package/'conditions.json').read_bytes()).hexdigest(),
                'fixed_languages':deepcopy(spec['fixed_languages'])}

    def task_for_condition(self, language, base_task=None):
        self._bundle(language)
        original = read_json(self.package/'task.json')
        task = deepcopy(original if base_task is None else base_task)
        if task['task_id'] != original['task_id'] or task['domain'] != 'government':
            raise ConstructionError('Condition cannot change task identity')
        task['language']['tool_descriptions'] = language
        task['language']['tool_error_messages'] = language
        task['environment']['tools_ref'] = REFS[language]
        return task

    def load_condition_trial(self, language='en', **kwargs):
        from runtime.runner import load_trial
        if 'task_override' in kwargs or 'tool_error_messages' in kwargs:
            raise ConstructionError('Condition overrides are not supported')
        task = self.task_for_condition(language)
        return load_trial(task['task_id'],task_override=task,
                          tool_error_messages=self.error_messages_for(language),**kwargs)
