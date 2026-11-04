"""Source LMS methods, transactional failures and explicit task permissions."""
from copy import deepcopy
from functools import lru_cache
import json
from pathlib import Path
import re

from integrations.teacharena.upstream import toolkits


def error(code, message):
    return {'ok': False, 'committed': False,
            'error': {'code': code, 'message': message, 'commit_state': 'not_committed'}}


def json_value(value):
    if hasattr(value, 'model_dump'):
        return value.model_dump(mode='json')
    if isinstance(value, list):
        return [json_value(x) for x in value]
    if isinstance(value, dict):
        return {k: json_value(v) for k, v in value.items()}
    return value


class LmsHandler:
    def __init__(self, task, state):
        self.task, self.state = task, state
        self.db, self.kits, self.methods = toolkits(state)

    def _scope(self, args):
        permissions = self.task['environment']['permissions']
        courses = set(permissions['course_ids'])
        for key in ('course_id',):
            if args.get(key) is not None and args[key] not in courses:
                return False
        for key, collection in [('quiz_id','quiz_records'), ('assignment_id','assignment_records')]:
            if key in args:
                matches = [v for v in self.state[collection].values()
                           if v.get(key) == args[key]]
                if not matches or any(v['course_id'] not in courses for v in matches):
                    return False
        student_courses={args['course_id']} if args.get('course_id') else courses
        students = {v['student_id'] for v in self.state['enrollments'].values() if v['course_id'] in student_courses}
        recipients = students | set(permissions['additional_recipient_ids'])
        for key in ('student_id', 'user_id'):
            if key in args and args[key] not in students:
                return False
        if 'recipient_ids' in args and not set(args['recipient_ids']) <= recipients:
            return False
        return True

    def call(self, name, args, context):
        if (name not in self.methods or not self._scope(args)
                or name=='list_messages' and not args.get('course_id')
                or name=='submit_grades_batch' and any(not self._scope({**args,**g}) for g in args.get('grades',[]))):
            return error('FORBIDDEN', 'الأداة أو المقرر أو المستلم خارج الصلاحيات المحدّدة لهذه المهمة.')
        before = deepcopy(self.state)
        # Domain code stays unmodified. On failure discard partial source effects.
        try:
            value = self.methods[name](**args)
            current = self.db.model_dump(mode='json')
            changed = current != before
            self.state.clear()
            self.state.update(current)
            return {'ok': True, 'committed': changed, 'result': {'data': public_result(json_value(value))}}
        except (ValueError, KeyError, TypeError) as exc:
            self.db, self.kits, self.methods = toolkits(before)
            return error('INVALID_RESOURCE', str(exc))


@lru_cache(maxsize=1)
def projection():
    path=Path(__file__).resolve().parents[2]/'packs/teaching_workflows/projection.ar.json'
    return json.loads(path.read_text()) if path.exists() else {}


def public_result(value):
    if isinstance(value,dict):
        # The release itself recommends hiding this oracle aggregation.
        return {k:public_result(v) for k,v in value.items() if k!='per_kc_correct'}
    if isinstance(value,list):return [public_result(v) for v in value]
    if isinstance(value,str):return projection().get(value,value)
    return value


def source_permissions(source):
    """Derive permission scope from public source instructions, never gold calls."""
    text = source['user_scenario']['instructions']['task_instructions']
    courses = sorted(set(re.findall(r'\b[A-Z]+\d+_F\d+\b', text)))
    recipients = sorted(set(re.findall(r'\b(?:advisor|incoming_instructor|instructor)_[a-zA-Z0-9_]+\b', text)))
    if not courses:
        raise ValueError('No explicit source course permission scope')
    return {'course_ids': courses, 'additional_recipient_ids': recipients}
