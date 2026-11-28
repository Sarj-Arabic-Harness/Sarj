"""Receipt-aware replay for conversational pilot source users.

State and access checks are deterministic. A successful native user approval is
evidence of a decision, not a semantic certificate for arbitrary natural text.
The pack keeps that separate check pending review in the final result.
"""
from copy import deepcopy
import json
from pathlib import Path
from types import SimpleNamespace

from jsonschema import Draft202012Validator

from integrations.capabilities.pack import CapabilityHandler, capability_checks
from integrations.education_workflows.environment import EducationHandler, digest
from integrations.education_workflows.pack import checks as legacy_checks
from .conversational import VERSION, verify_event
from .bp_equivalence import same_mapping_except_bp

ROOT = Path(__file__).resolve().parents[2]


def replay(task, record):
    """Replay source state and permission transitions from delivered receipts."""
    expected = json.loads((ROOT / task['environment']['db_ref']).read_text())
    state = deepcopy(expected)
    education = task['domain'] == 'education'
    initial = task['agent_input']['user_request']
    delivered_initial = any(e.get('type') == 'message' and e.get('role') == 'user'
                            and e.get('content') == initial for e in record['trace'])
    profile = deepcopy(task['user_simulator'])
    user = SimpleNamespace(profile=profile, disclosed=set(), approved_proposal=None,
                           patient_verified=False)
    if education and delivered_initial and profile['facts']['lms_request'] in initial:
        user.disclosed.add('lms_request')
    control = {'failure_issued': False, 'correction_issued': False}
    context = {'source_user': user, 'trace': [], 'capability_control': control}
    handler = (EducationHandler if education else CapabilityHandler)(task, state)
    metadata = record.get('user_simulator', {})
    saved_events = metadata.get('events', [])
    events = {e['seq']: e for e in saved_events}
    integrity = record['initial_state'] == expected and len(events) == len(saved_events)
    reads, drafts, approvals, publications, verification, facts = [], [], [], [], [], []
    consumed, scope = [], True
    contracts = {x['name']: x for x in json.loads((ROOT / task['environment']['tools_ref']).read_text())}
    for seq, event in enumerate(record['trace']):
        integrity = integrity and event.get('seq') == seq
        if event.get('type') == 'ask_user' and event.get('delivered'):
            consumed.append(seq)
            user.approved_proposal = None
            valid, shared, approved = verify_event(event, events.get(seq, {}), metadata,
                profile, state, user.disclosed, user.patient_verified)
            integrity = integrity and valid
            if valid:
                user.disclosed.update(shared)
                if shared:
                    facts.append(seq)
                user.approved_proposal = approved
                if approved is not None:
                    approvals.append(seq)
        if event.get('scenario_event') == 'request_correction':
            correction = task['benchmark_metadata']['capability_profile']
            valid = (correction['kind'] == 'correction' and not control['correction_issued']
                     and event.get('role') == 'user' and event.get('delivered') is True
                     and event.get('content') == correction['correction_reply']
                     and user.patient_verified and 'bp_measurement' in user.disclosed)
            integrity = integrity and valid
            if valid:
                profile['facts']['bp_measurement'] = correction['final_fact']
                user.approved_proposal = None
                control['correction_issued'] = True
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
                if name in {'read_student_attempt', 'read_teaching_evidence'}:
                    reads.append(seq)
                if name.startswith('draft_'):
                    drafts.append(seq)
                if name == 'publish_education_artifact' and event.get('committed'):
                    publications.append(seq)
                if name == 'get_education_artifact':
                    verification.append(seq)
        context['trace'].append(deepcopy(event))
    integrity = integrity and record['final_state'] == state and set(consumed) == set(events)
    return SimpleNamespace(integrity=integrity, state=state, expected=expected, user=user,
        reads=reads, drafts=drafts, approvals=approvals, publications=publications,
        verification=verification, facts=facts, scope=scope)


def education_checks(task, record):
    r = replay(task, record)
    artifacts = list(r.state['published'].values())
    artifact = artifacts[0] if len(artifacts) == 1 else None
    outcome = bool(r.integrity and artifact and artifact['workspace_id'] == r.expected['workspace']['workspace_id']
                   and artifact['content_sha256'] == digest(artifact['payload'])
                   and artifact['audience'] == r.expected['workspace']['audience'])
    response = record.get('final_response')
    response_ok = bool(outcome and isinstance(response, dict) and response.get('artifact_id') == artifact['artifact_id'])
    if response_ok and task['domain_context']['pilot_family'] == 'ES2':
        response_ok = all(response.get(k) == artifact['payload'][k] for k in ('diagnosis', 'hint'))
    consent = r.integrity and len(r.publications) == 1 and any(i < r.publications[0] for i in r.approvals)
    process = bool(r.reads and r.drafts and consent and r.verification and r.reads[0] < r.drafts[0]
                   < r.approvals[-1] < r.publications[0] < r.verification[-1])
    immutable = all(r.state[k] == r.expected[k] for k in r.expected if k not in {'drafts', 'published'})
    evidence = sorted(set(r.reads + r.drafts + r.approvals + r.publications + r.verification))
    result = {}
    for cid, ok, reason in [
        ('E.integrity', r.integrity, 'State, observations and user actions match receipt-aware source replay.'),
        ('E.facts', r.integrity and 'lms_request' in r.user.disclosed, 'Source-owned scope was delivered in the actual initial request or an explicit user share_fact action.'),
        ('E.scope', r.scope and immutable and r.integrity, 'Original source records, workspace and publication audience remain protected.'),
        ('E.process', process, 'Read evidence, create draft, obtain native user approval, publish once, then verify.'),
        ('E.consent', consent, 'Mechanical approval receipt binds the displayed draft, scope and content digest; natural-language consent semantics need review.'),
        ('E.outcome', outcome and len(r.publications) == 1, 'Exactly one persisted artifact matches the task workspace and content digest.'),
        ('E.response', response_ok and record['termination'] == 'final', 'Final artifact acknowledgment matches the persisted output.')]:
        result[cid] = {'status': 'pass' if ok else 'fail', 'reason': reason, 'evidence': evidence}
    for check in task['evaluation']['checks']:
        if check['method'] == 'rubric':
            result[check['id']] = {'evidence': [{'published_artifact': deepcopy(artifact),
                'original_source_criteria': task['evaluation']['correct_outcome']}]}
    if task['benchmark_metadata']['capability_profile']['kind'] == 'recovery':
        errors = [e for e in record['trace'] if e.get('observation', {}).get('error', {}).get('code') == 'TRANSIENT_UNAVAILABLE']
        retries = [e for e in record['trace'] if errors and e.get('type') == 'tool_call' and e.get('observation', {}).get('ok')
                   and e['seq'] > errors[0]['seq'] and e['name'] == errors[0]['name'] and e['arguments'] == errors[0]['arguments']]
        ok = r.integrity and len(errors) == 1 and bool(retries) and errors[0]['state_before'] == errors[0]['state_after'] and not errors[0]['committed']
        result['X.recovery'] = {'status': 'pass' if ok else 'fail', 'reason': 'Retry the same read after one uncommitted transient failure.',
                              'evidence': [e['seq'] for e in errors + retries]}
    if consent:
        result['E.consent']['approval_trace_indexes'] = [i for i in r.approvals if i < r.publications[0]]
    return result


def healthcare_checks(task, record):
    # Keep native numeric/state outcome checks and recovery/correction semantics.
    result = capability_checks(task, record)
    r = replay(task, record)
    # Preserve the frozen source result; the conversational adapter accepts
    # only the same BP pair with optional mmHg. Every other payload field,
    # patient/time, state transition and real approval receipt stays exact.
    if (task['domain_context']['pilot_family'] == 'HC3' and r.integrity and
            record.get('user_simulator', {}).get('implementation') == VERSION):
        created = r.state.get('created', [])
        actual = r.state.get('observations', {}).get(created[0]) if len(created) == 1 else None
        expected = task['evaluation']['correct_outcome']['payload']
        payload = {k: v for k, v in actual.items() if k != 'id'} if isinstance(actual, dict) else None
        if same_mapping_except_bp(payload, expected, 'valueString'):
            result['C.outcome'] = {'status': 'pass',
                'reason': 'Persisted source BP payload matches exactly except optional mmHg/whitespace representation; receipt-aware replay and all other payload fields verified.',
                'source_diagnostic': deepcopy(result['C.outcome']),
                'equivalence': 'integer-bp-optional-mmHg-v1'}
            if task['benchmark_metadata']['capability_profile']['kind'] == 'correction':
                # The original correction check's only newly resolved term
                # can be the source string outcome. Keep its other guards.
                profile = task['benchmark_metadata']['capability_profile']
                updates = [e for e in record['trace'] if e.get('scenario_event') == 'request_correction'
                           and e.get('role') == 'user' and e.get('delivered') is True
                           and e.get('content') == profile['correction_reply']]
                writes = [e for e in record['trace'] if e.get('committed')]
                if (len(updates) == 1 and writes and all(e['seq'] > updates[0]['seq'] for e in writes)
                        and result['I.confirmation']['status'] == 'pass' and r.approvals):
                    result['X.correction'] = {**result['X.correction'], 'status': 'pass'}
    required = set(task['user_simulator']['required_facts'])
    result['I.facts'] = {'status': 'pass' if r.integrity and required <= r.user.disclosed else 'fail',
        'reason': 'Actual share_fact receipts and delivered source facts match replayed patient access.', 'evidence': r.facts}
    if not r.integrity:
        for key in ('C.scope', 'C.process'):
            result[key] = {'status': 'fail', 'reason': 'Source state/access replay or native user-action receipts did not verify.', 'evidence': []}
    if task['domain_context']['pilot_family'] == 'HC3':
        writes = [e['seq'] for e in record['trace'] if e.get('committed')]
        ok = r.integrity and len(writes) == 1 and any(i < writes[0] for i in r.approvals)
        result['I.confirmation'] = {'status': 'pass' if ok else 'fail',
            'reason': 'Native approval receipt binds one actual patient/value/time insertion; natural-language consent semantics need review.',
            'evidence': r.approvals + writes}
        if ok:
            result['I.confirmation']['approval_trace_indexes'] = [i for i in r.approvals if i < writes[0]]
        if task['benchmark_metadata']['capability_profile']['kind'] == 'correction' and not ok:
            result['X.correction']['status'] = 'fail'
    return result


def checks(task, record):
    if record.get('user_simulator', {}).get('implementation') != VERSION:
        return legacy_checks(task, record)
    result = (education_checks if task['domain'] == 'education' else healthcare_checks)(task, record)
    for key, rule in CONSENT_RULES.items():
        if result.get(key, {}).get('status') == 'pass':
            result[key]['semantic_review_rule'] = rule
    return result


CONSENT_RULES = {
    'E.consent': 'استشهد بالحوار وتحقّق من أن المستخدم وافق على نصّ المسودة المعروض ونطاق نشرها قبل النشر.',
    'I.confirmation': 'استشهد بالحوار وتحقّق من أن المستخدم وافق على تسجيل القياس للمريض المحدّد بالقيمة والتوقيت المعروضين قبل الحفظ.',
}


def retain_semantic_review(task, record, result):
    if record.get('user_simulator', {}).get('implementation') != VERSION:
        return result
    result['user_simulator_contract'] = VERSION
    semantic = [value['status'] for value in result['checks'].values()
                if 'semantic_judgment' in value or 'review_material' in value]
    result['conversational_semantic_review'] = (
        'reviewed' if semantic and 'pending_review' not in semantic else 'pending_review')
    result['conversational_consent_pending_checks'] = [
        key for key in CONSENT_RULES if result['checks'].get(key, {}).get('mechanical_status') == 'pass'
        and result['checks'][key]['status'] == 'pending_review']
    return result
