"""Offline protocol controls. Private MathDial gold is engineering-only."""
from copy import deepcopy
from functools import lru_cache
import json
from pathlib import Path
import sys
from integrations.interactive500.user import QUESTIONS, PREFIXES


@lru_cache(maxsize=1)
def source_cases():
    return {t['benchmark_metadata']['underlying_case_id']: t for t in json.loads(
        (Path(__file__).resolve().parents[1] / 'packs/agent500/ar/tasks.json').read_text())}


def feedback_fixture(gold):
    return {'diagnosis': gold.get('first_error_ar_draft') or 'مسودة ضبط هندسي فقط؛ تشخيص أول خطأ في هذه الحالة غير معتمد.',
            'hint': gold.get('hint_ar') or 'تلميح ضبط هندسي لفحص مسار الحفظ؛ تبقى ملاءمته التربوية معلّقة.'}


def action(view, mode='positive'):
    context = json.loads(view['agent_input']['context']); family = context['family']; wid = context['workspace_id']
    if not any(t['name'] == 'publish_education_artifact' for t in view['tools']):
        raise ValueError('Education workflow controls require actual workspace tools')
    users = '\n'.join(str(m['content']) for m in view['conversation'] if m['role'] == 'user')
    tools = [m for m in view['conversation'] if m['role'] == 'tool']
    def call(name, args): return {'type': 'tool_call', 'name': name, 'arguments': args, 'call_id': 'education-' + str(len(tools))}
    if PREFIXES['lms_request'] not in users and 'مساحة العمل المصرّح بها:' not in users:
        return {'type': 'ask_user', 'question': QUESTIONS['lms_request']}
    if mode == 'negative':
        content = {'artifact_id': 'not-saved'}
        if family == 'ES2':
            gold = source_cases()[wid.removeprefix('edu:')]['evaluation']['correct_outcome']
            content.update(feedback_fixture(gold))
        else:
            content['summary'] = 'ضابط سلبي يقدّم نصًا دون نتيجة محفوظة.'
        return {'type': 'final', 'content': content}
    if tools and tools[-1]['content'].get('error', {}).get('code') == 'TRANSIENT_UNAVAILABLE':
        previous = next(m['tool_call'] for m in reversed(view['conversation']) if 'tool_call' in m)
        return call(previous['name'], deepcopy(previous['arguments']))
    successful = [m for m in tools if m['content'].get('ok')]
    def last(name): return next((m['content']['result'] for m in reversed(successful) if m['name'] == name), None)
    index = last('list_education_records')
    if not index: return call('list_education_records', {'workspace_id': wid})
    name = 'read_student_attempt' if family == 'ES2' else 'read_teaching_evidence'
    evidence = last(name)
    if not evidence:
        args = {'workspace_id': wid}
        if family == 'ET6': args['evidence_ids'] = [r['evidence_id'] for r in index['records']]
        return call(name, args)
    draft_name = 'draft_student_feedback' if family == 'ES2' else 'draft_teaching_action_plan'
    draft = last(draft_name)
    if not draft:
        ids = [r['evidence_id'] for r in evidence['records']]
        args = {'workspace_id': wid, 'revision': evidence['revision']}
        if family == 'ES2':
            gold = source_cases()[wid.removeprefix('edu:')]['evaluation']['correct_outcome']
            args.update(focus_step_id=evidence['attempt_steps'][0]['step_id'],
                        **feedback_fixture(gold), evidence_ids=ids)
        else:
            # No source gold prose exists: do not fabricate a certified answer.
            args.update(actions=[{'target_evidence_id': ids[0], 'evidence_ids': ids,
                                  'action': 'مسودة ضبط هندسي لفحص حفظ خطة المعلّم؛ ليست حكمًا تربويًا معتمدًا.',
                                  'rationale': 'هذا ضابط للأدوات والحالة فقط، وتبقى جميع معايير المصدر الدلالية معلّقة.'}],
                        overall_rationale='ضابط هندسي لا يقدّم قياسًا لأداء نموذج أو إثباتًا لصحة المحتوى.')
        return call(draft_name, args)
    artifact = last('publish_education_artifact')
    if not artifact:
        if 'أوافق على نشر هذه النسخة' not in users:
            return {'type': 'ask_user', 'question': draft['approval_question'], 'proposal': draft['proposal']}
        return call('publish_education_artifact', {'workspace_id': wid, 'draft_id': draft['draft_id'],
            'content_sha256': draft['content_sha256'], 'idempotency_key': 'delivery-' + wid})
    if not last('get_education_artifact'):
        return call('get_education_artifact', {'workspace_id': wid, 'artifact_id': artifact['artifact_id']})
    content = {'artifact_id': artifact['artifact_id']}
    content.update({k: artifact['payload'][k] for k in ('diagnosis', 'hint')} if family == 'ES2' else {'summary': 'حُفظت خطة الضبط الهندسي في لوحة المعلّم الخاصة؛ صحة المحتوى غير مُعتمدة.'})
    return {'type': 'final', 'content': content}


if __name__ == '__main__':
    for line in sys.stdin:
        print(json.dumps(action(json.loads(line)['public_view'], sys.argv[1] if len(sys.argv) > 1 else 'positive'), ensure_ascii=False), flush=True)
