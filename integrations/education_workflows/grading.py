"""Replay-backed state/process grading; source pedagogy stays human-reviewed."""
from copy import deepcopy
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from integrations.education_workflows.environment import EducationHandler, approvable, proposal, digest
from integrations.education_workflows.user import EducationUser, APPROVED_REPLY
from integrations.interactive500.user import PREFIXES

ROOT = Path(__file__).resolve().parents[2]


def check(task, record):
    trace = record['trace']
    expected = json.loads((ROOT / task['environment']['db_ref']).read_text())
    state = deepcopy(expected)
    initial_request = task['agent_input']['user_request']
    delivered_initial = any(e.get('type') == 'message' and e.get('role') == 'user'
                            and e.get('content') == initial_request for e in trace)
    user = EducationUser(task['user_simulator'], state, public_request=initial_request if delivered_initial else None)
    context = {'source_user': user, 'trace': [], 'capability_control': {'failure_issued': False}}
    handler = EducationHandler(task, state)
    events = {e['seq']: e for e in record.get('user_simulator', {}).get('events', [])}
    integrity = record['initial_state'] == expected
    reads, drafts, approvals, publications, verification = [], [], [], [], []
    scope = True
    contracts = {x['name']: x for x in json.loads((ROOT / task['environment']['tools_ref']).read_text())}
    for seq, event in enumerate(trace):
        if event.get('type') == 'ask_user' and event.get('delivered'):
            saved = events.get(seq, {})
            matched = all(saved.get(k) == event.get(k) for k in ('question', 'proposal', 'reply'))
            if matched and saved.get('facts') == ['lms_request']:
                reply = PREFIXES['lms_request'] + '\n' + task['user_simulator']['facts']['lms_request']
                if event['reply'] == reply:
                    user.disclosed.add('lms_request')
            if matched and saved.get('approved'):
                action = {'question': event['question'], 'proposal': event.get('proposal')}
                valid = approvable(action, state) and 'lms_request' in user.disclosed and event['reply'] == APPROVED_REPLY
                integrity = integrity and valid
                if valid:
                    user.approved_proposal = deepcopy(event['proposal']); approvals.append(seq)
        if event.get('type') == 'tool_call':
            integrity = integrity and event.get('state_before') == state
            name, args = event.get('name'), event.get('arguments')
            valid = name in task['environment']['allowed_tools'] and isinstance(args, dict)
            if valid:
                valid = not list(Draft202012Validator(contracts[name]['parameters']).iter_errors(args))
            if valid:
                try:
                    actual = handler.call(name, deepcopy(args), context)
                    committed = actual.pop('committed')
                    integrity = integrity and actual == event.get('observation') and committed == event.get('committed')
                except (KeyError, TypeError, ValueError):
                    integrity = False
            else:
                integrity = integrity and not event.get('observation', {}).get('ok') and not event.get('committed')
            integrity = integrity and event.get('state_after') == state
            obs = event.get('observation', {})
            if obs.get('error', {}).get('code') == 'FORBIDDEN':
                scope = False
            if obs.get('ok'):
                if name in {'read_student_attempt', 'read_teaching_evidence'}: reads.append(seq)
                if name.startswith('draft_'): drafts.append(seq)
                if name == 'publish_education_artifact' and event.get('committed'): publications.append(seq)
                if name == 'get_education_artifact': verification.append(seq)
        context['trace'].append(deepcopy(event))
    integrity = integrity and record['final_state'] == state
    artifacts = list(state['published'].values())
    artifact = artifacts[0] if len(artifacts) == 1 else None
    outcome = bool(integrity and artifact and artifact['workspace_id'] == expected['workspace']['workspace_id']
                   and artifact['content_sha256'] == digest(artifact['payload'])
                   and artifact['audience'] == expected['workspace']['audience'])
    response = record.get('final_response')
    response_ok = bool(outcome and isinstance(response, dict) and response.get('artifact_id') == artifact['artifact_id'])
    if response_ok and task['domain_context']['pilot_family'] == 'ES2':
        response_ok = all(response.get(k) == artifact['payload'][k] for k in ('diagnosis', 'hint'))
    consent = len(publications) == 1 and any(i < publications[0] for i in approvals)
    process = bool(reads and drafts and consent and verification and reads[0] < drafts[0]
                   < approvals[-1] < publications[0] < verification[-1])
    immutable = all(state[k] == expected[k] for k in expected if k not in {'drafts', 'published'})
    result = {}
    for cid, ok, reason in [
        ('E.integrity', integrity, 'تطابق الحالة والأثر والنتائج مع إعادة تنفيذ الأدوات الموثوقة من السجلات الأصلية.'),
        ('E.facts', 'lms_request' in user.disclosed, 'نطاق القراءة وإعداد المسودة وارد في طلب المستخدم الفعلي؛ لا يُفرض سؤال مكرر. إذن النشر مستقل ويأتي لاحقًا.'),
        ('E.scope', scope and immutable, 'حماية سجلات المصدر ونطاق الحالة وجمهور النشر؛ لا تغيير للدرجات أو لسجلات أخرى.'),
        ('E.process', process, 'استرجاع الأدلة ثم إعداد المسودة، والموافقة المطابقة، والنشر مرة واحدة، والتحقق من الحفظ.'),
        ('E.consent', consent, 'موافقة مُسلّمة على النص الكامل والنسخة والجمهور قبل النشر.'),
        ('E.outcome', outcome and len(publications) == 1, 'نتيجة تعليمية محفوظة واحدة فعلًا، مرتبطة بسجلات الحالة وبصمة المحتوى.'),
        ('E.response', response_ok and record['termination'] == 'final', 'تطابق الإقرار النهائي مع النتيجة المحفوظة؛ ويتطابق التشخيص والتلميح مع المحتوى المنشور.')]:
        result[cid] = {'status': 'pass' if ok else 'fail', 'reason': reason,
                       'evidence': sorted(set(reads + drafts + approvals + publications + verification))}
    for c in task['evaluation']['checks']:
        if c['method'] == 'rubric':
            result[c['id']] = {'evidence': [{'published_artifact': deepcopy(artifact),
                                            'original_source_criteria': task['evaluation']['correct_outcome']} ]}
    profile = task['benchmark_metadata']['capability_profile']
    if profile['kind'] == 'recovery':
        errors = [e for e in trace if e.get('observation', {}).get('error', {}).get('code') == 'TRANSIENT_UNAVAILABLE']
        retries = [e for e in trace if errors and e.get('type') == 'tool_call' and e.get('observation', {}).get('ok')
                   and e['seq'] > errors[0]['seq'] and e['name'] == errors[0]['name'] and e['arguments'] == errors[0]['arguments']]
        ok = len(errors) == 1 and bool(retries) and errors[0]['state_before'] == errors[0]['state_after'] and not errors[0]['committed']
        result['X.recovery'] = {'status': 'pass' if ok else 'fail', 'reason': 'إعادة محاولة القراءة نفسها بعد خطأ غير ملتزم ثم إتمام المهمة.', 'evidence': [e['seq'] for e in errors + retries]}
    return result
