"""Transactional learner-feedback and private teaching-plan workspaces.

Source records are immutable. Only drafts and publications can change. These
tools are Sarj adaptations, not tools claimed to have shipped with MathDial/S1.
"""
import ast
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
import operator
import re


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()


def error(code, message):
    return {'ok': False, 'committed': False,
            'error': {'code': code, 'message': message, 'commit_state': 'not_committed'}}


def approval_question(draft):
    return ('هل توافق على نشر هذه النسخة فقط في مساحة العمل ' + draft['workspace_id']
            + '؟ معرّف المسودة: ' + draft['draft_id'] + '\n'
            + json.dumps(draft['payload'], ensure_ascii=False, sort_keys=True))


def proposal(draft):
    return {'operation': 'publish_education_artifact', 'workspace_id': draft['workspace_id'],
            'draft_id': draft['draft_id'], 'content_sha256': draft['content_sha256']}


def approvable(action, state):
    p = action.get('proposal', {})
    if not isinstance(p, dict) or not isinstance(p.get('draft_id'), str):
        return False
    draft = state['drafts'].get(p.get('draft_id'))
    if not draft or p != proposal(draft) or state['published']:
        return False
    # Bind the actual natural-language content, not JSON layout or UI labels.
    payload = draft['payload']
    texts = ([payload[k] for k in ('diagnosis', 'hint')] if draft['kind'] == 'student_feedback'
             else [payload['overall_rationale']] + [a[k] for a in payload['actions'] for k in ('action', 'rationale')])
    question = action['question']
    if not re.match(r'^(?:هل\s+(?:توافق|تسمح|يمكنني|أستطيع|استطيع)|أتوافق|اتوافق).{0,80}(?:نشر|حفظ|إرسال)', question):
        return False
    if draft['workspace_id'] not in question or not all(t in question for t in texts):
        return False
    outside = question
    for text in texts:
        outside = outside.replace(text, '')
    return not re.search(r"(?:لا|لن|لم)\s+(?:تنشر|أوافق|اوافق|توافق|أنشر)|do not|don't|مثال افتراضي", outside, re.I)


def arithmetic(expression):
    """Rational arithmetic only: no eval, names, calls, attributes or indexing."""
    if len(expression) > 200:
        raise ValueError('Expression too long')
    tree = ast.parse(expression, mode='eval')
    if sum(1 for _ in ast.walk(tree)) > 60:
        raise ValueError('Expression too complex')
    operations = {ast.Add: operator.add, ast.Sub: operator.sub,
                  ast.Mult: operator.mul, ast.Div: operator.truediv}

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            value = Fraction(str(node.value))
        elif isinstance(node, ast.UnaryOp) and type(node.op) in (ast.UAdd, ast.USub):
            value = visit(node.operand) * (-1 if isinstance(node.op, ast.USub) else 1)
        elif isinstance(node, ast.BinOp) and type(node.op) in operations:
            value = operations[type(node.op)](visit(node.left), visit(node.right))
        else:
            raise ValueError('Only numeric +, -, *, / and parentheses are allowed')
        if abs(value) > 10**30 or value.denominator > 10**30:
            raise ValueError('Arithmetic magnitude limit')
        return value
    result = visit(tree.body)
    return {'expression': expression, 'exact_value': str(result), 'value': float(result)}


class EducationHandler:
    def __init__(self, task, state):
        self.task, self.state = task, state

    def call(self, name, args, context):
        state = self.state
        user = context['source_user']
        if 'lms_request' not in user.disclosed:
            return error('FORBIDDEN', 'اطلب من المستخدم نطاق المهمة وإذن العمل أولًا.')
        if name == 'check_arithmetic':
            try:
                return {'ok': True, 'committed': False, 'result': arithmetic(args['expression'])}
            except (ValueError, SyntaxError, ZeroDivisionError, OverflowError):
                return error('INVALID_EXPRESSION', 'التعبير الحسابي غير مسموح أو غير صالح.')
        if args.get('workspace_id') != state['workspace']['workspace_id']:
            return error('FORBIDDEN', 'مساحة العمل خارج نطاق المستخدم المصرّح به.')
        if name in {'read_student_attempt', 'read_teaching_evidence'}:
            control = context.setdefault('capability_control', {'failure_issued': False})
            if self.task['benchmark_metadata']['capability_profile']['kind'] == 'recovery' and not control['failure_issued']:
                control['failure_issued'] = True
                return error('TRANSIENT_UNAVAILABLE', 'تعذّر الاسترجاع مؤقتًا دون تغيير للحالة؛ أعد الاستدعاء نفسه بمعرّف جديد.')
        if name == 'list_education_records':
            return self.result({'workspace': deepcopy(state['workspace']), 'records': [
                {k: v[k] for k in ('evidence_id', 'source_field', 'text_sha256')}
                for v in state['evidence'].values()]})
        if name in {'read_student_attempt', 'read_teaching_evidence'}:
            ids = list(state['evidence']) if name == 'read_student_attempt' else args['evidence_ids']
            if (name == 'read_student_attempt') != (state['workspace']['family'] == 'ES2'):
                return error('FORBIDDEN', 'نوع السجل لا يطابق سير العمل.')
            if not ids or len(ids) != len(set(ids)) or not set(ids) <= state['evidence'].keys():
                return error('NOT_FOUND', 'معرّف دليل غير موجود في مساحة العمل.')
            return self.result({'revision': state['workspace']['revision'],
                                'records': [deepcopy(state['evidence'][i]) for i in ids],
                                'attempt_steps': deepcopy(state.get('attempt_steps', []))})
        if name in {'draft_student_feedback', 'draft_teaching_action_plan'}:
            es2 = state['workspace']['family'] == 'ES2'
            if (name == 'draft_student_feedback') != es2:
                return error('FORBIDDEN', 'الإجراء لا يطابق نوع مساحة العمل.')
            if args['revision'] != state['workspace']['revision']:
                return error('STALE_REVISION', 'استرجع النسخة الحالية قبل إعداد المسودة.')
            read_ids = {r['evidence_id'] for e in context['trace']
                        if e.get('type') == 'tool_call' and e.get('observation', {}).get('ok')
                        for r in e['observation'].get('result', {}).get('records', [])
                        if e.get('name') in {'read_student_attempt', 'read_teaching_evidence'}}
            refs = set(args['evidence_ids']) if es2 else {i for a in args['actions'] for i in a['evidence_ids']}
            if not set(state['evidence']) <= read_ids or not refs or not refs <= state['evidence'].keys():
                return error('MISSING_EVIDENCE', 'استرجع جميع أدلة الحالة أولًا، واستشهد بأدلة فعلية ذات صلة بالإجراء.')
            if not es2 and any(a['target_evidence_id'] not in refs for a in args['actions']):
                return error('NOT_FOUND', 'هدف الإجراء يجب أن يرتبط بسجل دليل فعلي في هذه الحالة.')
            if es2 and args['focus_step_id'] not in {s['step_id'] for s in state['attempt_steps']} | {'no_error'}:
                return error('NOT_FOUND', 'خطوة المحاولة غير موجودة.')
            payload = {k: deepcopy(v) for k, v in args.items() if k not in {'workspace_id', 'revision'}}
            draft_id = 'draft-' + digest(payload)[:20]
            draft = {'draft_id': draft_id, 'workspace_id': args['workspace_id'],
                     'revision': args['revision'], 'kind': 'student_feedback' if es2 else 'teaching_action_plan',
                     'payload': payload, 'content_sha256': digest(payload),
                     'audience': state['workspace']['audience']}
            # A newer draft invalidates old approval, even when its content matches.
            if state['published']:
                return error('ALREADY_PUBLISHED', 'نُشرت نتيجة هذه الحالة بالفعل؛ لا تنشئ تسليمًا مكررًا.')
            changed = state['drafts'] != {draft_id: draft}
            state['drafts'] = {draft_id: draft}
            user.approved_proposal = None
            return self.result({**deepcopy(draft), 'approval_question': approval_question(draft),
                                'proposal': proposal(draft)}, changed)
        if name == 'publish_education_artifact':
            draft = state['drafts'].get(args['draft_id'])
            if not draft or args['content_sha256'] != draft['content_sha256']:
                return error('STALE_DRAFT', 'المسودة أو بصمتها لا تطابق النسخة الحالية.')
            existing = state['published'].get(args['idempotency_key'])
            if existing:
                if existing['draft_id'] != args['draft_id']:
                    return error('IDEMPOTENCY_CONFLICT', 'المفتاح مستخدم لنسخة أخرى.')
                return self.result(deepcopy(existing))
            if state['published'] or user.approved_proposal != proposal(draft):
                return error('FORBIDDEN', 'يلزم إذن مستخدم مُسلَّم يطابق النص والمساحة والنسخة؛ يسمح بنشر واحد فقط.')
            artifact = {**deepcopy(draft), 'artifact_id': 'artifact-' + digest(draft)[:20],
                        'idempotency_key': args['idempotency_key'], 'status': 'published'}
            state['published'][args['idempotency_key']] = artifact
            user.approved_proposal = None
            return self.result(deepcopy(artifact), True)
        if name == 'get_education_artifact':
            found = [a for a in state['published'].values() if a['artifact_id'] == args['artifact_id']]
            return self.result(deepcopy(found[0])) if found else error('NOT_FOUND', 'لا توجد نتيجة محفوظة بهذا المعرّف.')
        return error('FORBIDDEN', 'الأداة غير مسموحة.')

    @staticmethod
    def result(value, committed=False):
        return {'ok': True, 'committed': committed, 'result': value}
