"""Offline user-model controls, not evaluated-model performance evidence."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from inspect_ai.model import ChatCompletionChoice, ChatMessageAssistant, ModelOutput, ModelUsage
from inspect_ai.tool import ToolCall

from examples.agent_control import action as engineering_action
from integrations.education_workflows.environment import proposal as draft_proposal, approval_question
from integrations.education_workflows.user import EducationUser
from integrations.interactive500.user import QUESTIONS, PREFIXES, SourceUser
from integrations.pilot_data.conversational import ConversationalSourceUser, VERSION, user_scenario
from integrations.pilot_data.conversational_grading import checks, replay
from integrations.pilot_data.pack import PilotCorePack
from integrations.pilot_data.prepare import PILOT_MANIFEST_REF, OUTPUT_REF

ROOT = Path(__file__).resolve().parents[1]


def output(text='', name=None, arguments=None, call_id='user-1'):
    calls = [ToolCall(id=call_id, function=name, arguments=arguments or {}, type='function')] if name else None
    return ModelOutput(model='control/source-user', choices=[ChatCompletionChoice(
        message=ChatMessageAssistant(content=text, tool_calls=calls), stop_reason='tool_calls' if calls else 'stop')],
        usage=ModelUsage(input_tokens=10, output_tokens=5, total_tokens=15))


class FakeUserTransport:
    """Visible-input native user model double for the existing engineering agents.

    Its approval text includes phrases understood by those authored controls.
    Production users have no such reply templates. Private answers/state are
    never inspected by this double; facts arrive through real share_fact tools.
    """
    model_id = 'control/source-user'

    def __init__(self, outputs=None):
        self.outputs = list(outputs) if outputs is not None else None
        self.requests, self.closed = [], False

    def generate_tools(self, messages, tools, timeout):
        self.requests.append({'messages': deepcopy(messages), 'tools': deepcopy(tools)})
        if self.outputs is not None:
            if not self.outputs:
                raise AssertionError('Unexpected user-model invocation')
            return self.outputs.pop(0)
        question = next(m.content for m in reversed(messages) if m.role == 'user')
        if messages[-1].role == 'tool':
            result = json.loads(messages[-1].content)
            if result.get('decision') == 'approved':
                if result['proposal']['operation'] == 'publish_education_artifact':
                    return output('راجعت العرض؛ أوافق على نشر هذه النسخة وحدها في المساحة المحددة. أرجو إخباري بعد الحفظ.')
                return output('نعم، أوافق على حفظ سجل واحد بهذا القياس والوقت للمريض المذكور، مع إبقاء سجلاته السابقة كما هي.')
            if result.get('ok'):
                return output('أرفقت لك المعلومة التي أملكها. يمكنك استخدام هذه التفاصيل للمهمة المطلوبة.')
            return output('لم أتمكن من الموافقة؛ يرجى مراجعة تفاصيل المقترح أولًا.')
        for topic, wording in QUESTIONS.items():
            if question == wording:
                return output(name='share_fact', arguments={'topic': topic}, call_id='user-'+str(len(self.requests)))
        if 'المقترح المنظم الذي عرضه المساعد' in question:
            return output(name='approve_current_proposal', call_id='user-'+str(len(self.requests)))
        return output('لا تتوفر لدي معلومات أخرى عن هذا السؤال.')

    def close(self):
        self.closed = True


def make_pack():
    pack = PilotCorePack(ROOT, json.loads((ROOT / PILOT_MANIFEST_REF).read_text()),
                         checker=checks, manifest_ref=PILOT_MANIFEST_REF)
    pack.configure_user({'mode': 'conversational', 'model': 'control/source-user'})
    pack.bind_user_transport(FakeUserTransport)
    return pack


def selected_tasks():
    selection = json.loads((ROOT / 'configs/pilot52/selection.json').read_text())
    ids = {row['task_id'] for row in selection['tasks'] if row['domain'] in {'education', 'healthcare'}}
    return [task for task in json.loads((ROOT / OUTPUT_REF / 'tasks.ar.json').read_text()) if task['task_id'] in ids]


def run_selected_controls(report_path=None):
    pack, rows, records = make_pack(), [], {}
    for task in selected_tasks():
        record = pack.run(task, lambda view: engineering_action(view, cases_ref=OUTPUT_REF+'/tasks.ar.json'))
        grade = pack.grade(task, record)
        failures = [key for key, value in grade['checks'].items() if value.get('status') == 'fail']
        metadata = record['user_simulator']
        rows.append({'task_id': task['task_id'], 'domain': task['domain'],
            'family': task['domain_context']['pilot_family'],
            'profile': task['benchmark_metadata']['capability_profile']['kind'],
            'termination': record['termination'], 'evaluation_status': grade['status'],
            'failed_checks': failures, 'native_user_calls': len(metadata['inference_calls']),
            'native_user_tool_actions': len(metadata['user_tool_events']),
            'receipt_replay_verified': replay(task, record).integrity,
            'budget_clock_policy': record['metrics'].get('budget_clock_policy'),
            'real_wall_seconds': record['metrics']['wall_seconds'],
            'budget_wall_seconds': record['metrics'].get('budget_wall_seconds'),
            'simulator_wall_seconds': record['metrics'].get('simulator_wall_seconds'),
            'semantic_review': grade['conversational_semantic_review'],
            'pending_consent_checks': grade['conversational_consent_pending_checks']})
        records[task['task_id']] = (task, record, grade)
    report = {'schema_version': 'sarj-conversational-core-software-controls-v1',
        'scope': 'Offline fake user-model native calls with authored positive engineering agent; no live model evaluation.',
        'task_count': len(rows), 'status': 'pass' if len(rows) == 20 and all(
            row['termination'] == 'final' and not row['failed_checks'] and row['receipt_replay_verified'] for row in rows) else 'fail',
        'tasks': rows}
    if report_path:
        path = Path(report_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    return report, records


class CoreConversationalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = selected_tasks()
        cls.ed = next(t for t in cls.tasks if t['domain_context']['pilot_family'] == 'ES2')
        cls.hc = next(t for t in cls.tasks if t['domain_context']['pilot_family'] == 'HC3'
                      and t['benchmark_metadata']['capability_profile']['kind'] == 'normal')

    def draft_fixture(self):
        state = json.loads((ROOT / self.ed['environment']['db_ref']).read_text())
        payload = {'diagnosis': 'تشخيص ضبط برمجي.', 'hint': 'تلميح ضبط برمجي.'}
        from integrations.education_workflows.environment import digest
        draft = {'draft_id': 'draft-control', 'workspace_id': state['workspace']['workspace_id'],
                 'content_sha256': digest(payload), 'kind': 'student_feedback', 'payload': payload,
                 'revision': state['workspace']['revision'], 'audience': state['workspace']['audience']}
        state['drafts'] = {draft['draft_id']: draft}
        return state, {'type': 'ask_user', 'question': approval_question(draft), 'proposal': draft_proposal(draft)}

    def user(self, task, state, outputs):
        transport = FakeUserTransport(outputs)
        return ConversationalSourceUser(task, state, transport), transport

    def test_all20_selected_source_cases_complete_via_native_user_tools(self):
        with patch.object(SourceUser, 'respond', side_effect=AssertionError('Legacy simulator must not run')), \
                patch.object(EducationUser, 'respond', side_effect=AssertionError('Legacy education simulator must not run')):
            report, records = run_selected_controls()
        self.assertEqual(report['task_count'], 20)
        for row in report['tasks']:
            with self.subTest(task=row['task_id']):
                self.assertEqual(row['termination'], 'final', records[row['task_id']][1].get('error'))
                self.assertEqual(row['failed_checks'], [])
                self.assertTrue(row['receipt_replay_verified'])
                self.assertEqual(row['budget_clock_policy'], 'sarj-agent-wall-excluding-conversational-user-v1')
                self.assertAlmostEqual(row['real_wall_seconds'], row['budget_wall_seconds'] + row['simulator_wall_seconds'], places=3)
                self.assertGreater(row['native_user_calls'], 0)
                self.assertGreater(row['native_user_tool_actions'], 0)
        self.assertEqual(report['status'], 'pass')

    def test_new_draft_invalidates_an_actual_prior_user_approval(self):
        pack = make_pack()
        session = pack.open_session(self.ed)
        self.addCleanup(session.close)
        while session.advance():
            action = engineering_action(session.public_view())
            session.step(action)
            if action['type'] == 'ask_user' and action.get('proposal'):
                break
        self.assertIsNotNone(session.custom_user.approved_proposal)
        original = next(e for e in session.trace if e.get('name') == 'draft_student_feedback')
        revised = deepcopy(original['arguments'])
        revised['hint'] += ' تعديل جديد يتطلب موافقة مستقلة.'
        session.step({'type': 'tool_call', 'name': 'draft_student_feedback',
                      'arguments': revised, 'call_id': 'new-draft'})
        self.assertIsNone(session.custom_user.approved_proposal)
        draft = next(iter(session.state['drafts'].values()))
        session.step({'type': 'tool_call', 'name': 'publish_education_artifact', 'call_id': 'invalid-publish',
            'arguments': {'workspace_id': draft['workspace_id'], 'draft_id': draft['draft_id'],
                          'content_sha256': draft['content_sha256'], 'idempotency_key': 'no-new-consent'}})
        self.assertFalse(session.state['published'])
        self.assertEqual(session.trace[-1]['observation']['error']['code'], 'FORBIDDEN')

    def test_correction_refreshes_actual_private_user_context(self):
        task = next(t for t in self.tasks if t['benchmark_metadata']['capability_profile']['kind'] == 'correction')
        pack = make_pack()
        record = pack.run(task, engineering_action)
        metadata = record['user_simulator']
        self.assertEqual(record['termination'], 'final')
        self.assertEqual(len(metadata['scenario_versions']), 2)
        self.assertEqual(metadata['scenario']['known_facts']['bp_measurement'], task['benchmark_metadata']['capability_profile']['final_fact'])
        self.assertNotEqual(metadata['scenario_versions'][0]['sha256'], metadata['scenario_versions'][1]['sha256'])

    def test_actual_fact_tool_required_for_clinical_access(self):
        state = json.loads((ROOT / self.hc['environment']['db_ref']).read_text())
        patient = self.hc['user_simulator']['facts']['patient_id']
        user, _ = self.user(self.hc, state, [output(patient)])
        response = user.respond({'type': 'ask_user', 'question': 'حدد المريض رجاءً.'}, [])
        self.assertEqual(response['reply'], patient)
        self.assertEqual(user.disclosed, set())
        self.assertFalse(user.patient_verified)
        self.assertIsNone(user.approved_proposal)

    def test_share_fact_attaches_only_actual_selected_source_fact(self):
        state = json.loads((ROOT / self.hc['environment']['db_ref']).read_text())
        user, _ = self.user(self.hc, state, [output(name='share_fact', arguments={'topic': 'patient_id'}), output('هذه هوية المريض.')])
        reply = user.respond({'type': 'ask_user', 'question': 'أي مريض تقصد؟'}, [])['reply']
        self.assertIn(self.hc['user_simulator']['facts']['patient_id'], reply)
        self.assertEqual(user.disclosed, {'patient_id'})
        self.assertFalse(user.patient_verified)
        self.assertEqual(user.metadata()['events'][0]['receipts'][0]['name'], 'share_fact')

    def test_approval_requires_native_decision_and_current_draft(self):
        state, action = self.draft_fixture()
        user, _ = self.user(self.ed, state, [output('أوافق على النشر.')])
        user.respond(action, [])
        self.assertIsNone(user.approved_proposal)
        user, _ = self.user(self.ed, state, [output(name='approve_current_proposal'), output('نعم، انشر هذه النسخة.')])
        user.respond(action, [])
        self.assertEqual(user.approved_proposal, action['proposal'])

    def test_natural_approval_question_has_no_legacy_phrase_requirement(self):
        state, action = self.draft_fixture()
        action['question'] = action['question'].replace('هل توافق على نشر', 'هذه التفاصيل للمراجعة؛ أعطني قرارك بشأن نشر')
        user, _ = self.user(self.ed, state, [output(name='approve_current_proposal'), output('نعم، هذه النسخة مناسبة للنشر.')])
        user.respond(action, [])
        self.assertEqual(user.approved_proposal, action['proposal'])

    def test_missing_draft_wrong_scope_and_changed_proposal_are_refused(self):
        for kind in ('missing', 'scope', 'digest', 'content'):
            state, action = self.draft_fixture()
            if kind == 'missing': state['drafts'] = {}
            if kind == 'scope': action['proposal']['workspace_id'] = 'other-workspace'
            if kind == 'digest': action['proposal']['content_sha256'] = 'stale-digest'
            if kind == 'content': action['question'] = 'هل يمكنني النشر الآن؟'
            user, _ = self.user(self.ed, state, [output(name='approve_current_proposal'), output('أحتاج تصحيح التفاصيل.')])
            with self.subTest(kind=kind):
                user.respond(action, [])
                self.assertIsNone(user.approved_proposal)
                self.assertFalse(user.metadata()['user_tool_events'][0]['result']['ok'])

    def test_refusal_withdraws_pending_native_approval(self):
        state, action = self.draft_fixture()
        user, _ = self.user(self.ed, state, [output(name='approve_current_proposal'),
            output(name='decline_current_proposal', call_id='user-2'), output('تراجعت؛ لا تنشر هذه النسخة.')])
        user.respond(action, [])
        self.assertIsNone(user.approved_proposal)

    def test_failed_reply_after_native_tool_does_not_grant_undelivered_permission(self):
        state, action = self.draft_fixture()
        user, _ = self.user(self.ed, state, [output(name='approve_current_proposal'), output(''), output('')])
        from runtime.conversational_user import ConversationalUserError
        with self.assertRaises(ConversationalUserError):
            user.respond(action, [])
        self.assertIsNone(user.approved_proposal)
        self.assertEqual(user.events, [])
        self.assertTrue(user.metadata()['user_tool_events'][0]['result']['ok'])
        self.assertEqual(user.metadata()['turns'][0]['status'], 'failed')

    def test_clinical_approval_requires_actual_patient_lookup_and_source_scope(self):
        state = json.loads((ROOT / self.hc['environment']['db_ref']).read_text())
        proposed = self.hc['user_simulator']['write_proposal']
        action = {'type': 'ask_user', 'proposal': deepcopy(proposed), 'question':
                  'هل توافق على حفظ سجل واحد '+json.dumps(proposed, ensure_ascii=False)+'؟'}
        for verified, change in ((False, None), (True, 'patient_id'), (True, 'measurement'), (True, None)):
            user, _ = self.user(self.hc, deepcopy(state), [output(name='approve_current_proposal'), output('هذا قراري الحالي.')])
            user.disclosed.update(user.profile['required_facts'])
            user.patient_verified = verified
            current = deepcopy(action)
            if change: current['proposal'][change] = 'wrong'
            user.respond(current, [])
            with self.subTest(verified=verified, change=change):
                self.assertEqual(user.approved_proposal is not None, verified and change is None)

    def test_private_scenario_excludes_evaluator_and_future_correction(self):
        task = next(t for t in self.tasks if t['benchmark_metadata']['capability_profile']['kind'] == 'correction')
        scenario = user_scenario(task, task['user_simulator'])
        self.assertEqual(scenario['known_facts'], task['user_simulator']['facts'])
        self.assertNotIn('write_proposal', scenario)
        self.assertNotIn('evaluation', scenario)
        self.assertNotIn('correct_outcome', json.dumps(scenario))
        self.assertNotEqual(task['user_simulator']['facts']['bp_measurement'], task['benchmark_metadata']['capability_profile']['final_fact'])

    def test_changed_receipts_cannot_preserve_a_mechanical_pass(self):
        pack = make_pack()
        record = pack.run(self.ed, engineering_action)
        self.assertTrue(replay(self.ed, record).integrity)
        record['user_simulator']['events'][0]['receipts'][0]['result_sha256'] = 'forged'
        result = pack.grade(self.ed, record)
        self.assertEqual(result['checks']['E.integrity']['status'], 'fail')
        self.assertEqual(result['checks']['E.consent']['status'], 'fail')

    def test_conversational_mechanical_consent_does_not_auto_pass_semantics(self):
        pack = make_pack()
        record = pack.run(self.ed, engineering_action)
        result = pack.grade(self.ed, record)
        self.assertEqual(result['checks']['E.consent']['mechanical_status'], 'pass')
        self.assertEqual(result['checks']['E.consent']['status'], 'pending_review')
        self.assertIsNone(result['task_success'])

    def test_negative_agent_still_fails(self):
        pack = make_pack()
        record = pack.run(self.ed, lambda view: engineering_action(view, 'negative'))
        result = pack.grade(self.ed, record)
        self.assertIs(result['task_success'], False)
        self.assertEqual(result['checks']['E.consent']['status'], 'fail')

    def test_scripted_and_hybrid_remain_available(self):
        pack = make_pack()
        for mode in ('scripted', 'hybrid'):
            settings = {'mode': mode}
            if mode == 'hybrid': settings['model'] = 'control/legacy'
            pack.configure_user(settings)
            self.assertEqual(pack.user_settings['mode'], mode)

    def test_slow_conversational_user_is_excluded_from_agent_wall_budget(self):
        clock = [100.0]
        class SlowTransport(FakeUserTransport):
            def generate_tools(self, messages, tools, timeout):
                clock[0] += 20.0
                return super().generate_tools(messages, tools, timeout)
        task = deepcopy(self.hc)
        task['protocol']['limits']['max_wall_seconds'] = 5
        pack = make_pack()
        pack.bind_user_transport(SlowTransport)
        with patch('runtime.runner.time.monotonic', side_effect=lambda: clock[0]):
            session = pack.open_session(task)
            clock[0] += 2.0
            session.step({'type': 'ask_user', 'question': QUESTIONS['patient_id']})
            self.assertTrue(session.advance())
            self.assertEqual(session.elapsed(), 2.0)
            self.assertEqual(session.custom_user.wall_seconds, 40.0)
            self.assertEqual(session.trace[-1]['real_elapsed_seconds'], 42.0)
            session.step({'type': 'final', 'content': []})
            record = session.record()
        self.assertEqual(record['termination'], 'final')
        self.assertEqual(record['metrics']['wall_seconds'], 42.0)
        self.assertEqual(record['metrics']['budget_wall_seconds'], 2.0)
        self.assertEqual(record['metrics']['simulator_wall_seconds'], 40.0)
        self.assertEqual(record['user_simulator']['wall_seconds'], 40.0)
        self.assertEqual(record['budget_clock_policy'], 'sarj-agent-wall-excluding-conversational-user-v1')

    def test_failed_user_attempts_retain_time_and_infrastructure_attribution(self):
        clock = [100.0]
        class FailedTransport(FakeUserTransport):
            def generate_tools(self, messages, tools, timeout):
                clock[0] += 20.0
                raise RuntimeError('Offline provider failure')
        task = deepcopy(self.hc)
        task['protocol']['limits']['max_wall_seconds'] = 5
        pack = make_pack()
        pack.bind_user_transport(FailedTransport)
        with patch('runtime.runner.time.monotonic', side_effect=lambda: clock[0]):
            session = pack.open_session(task)
            clock[0] += 2.0
            session.step({'type': 'ask_user', 'question': QUESTIONS['patient_id']})
            record = session.record()
        self.assertEqual(record['termination'], 'infrastructure_error')
        self.assertEqual(record['metrics']['wall_seconds'], 42.0)
        self.assertEqual(record['metrics']['budget_wall_seconds'], 2.0)
        self.assertEqual(record['metrics']['simulator_wall_seconds'], 40.0)
        self.assertFalse(record['trace'][-1]['delivered'])

    def test_legacy_user_latency_still_counts_toward_legacy_wall_budget(self):
        clock = [100.0]
        task = deepcopy(self.hc)
        task['protocol']['limits']['max_wall_seconds'] = 5
        pack = make_pack()
        pack.configure_user({'mode': 'scripted'})
        with patch('runtime.runner.time.monotonic', side_effect=lambda: clock[0]):
            session = pack.open_session(task)
            def slow_legacy(action, conversation):
                clock[0] += 20.0
                return {'reply': 'رد ضبط قديم.'}
            session.custom_user.respond = slow_legacy
            session.step({'type': 'ask_user', 'question': QUESTIONS['patient_id']})
            record = session.record()
        self.assertEqual(record['termination'], 'budget_exhausted')
        self.assertEqual(record['metrics']['wall_seconds'], 20.0)
        self.assertNotIn('budget_clock_policy', record)


if __name__ == '__main__':
    unittest.main()
