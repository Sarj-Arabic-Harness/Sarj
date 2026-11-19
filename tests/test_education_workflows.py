"""Source fidelity and adversarial workflow controls, not semantic approvals."""
from copy import deepcopy
from contextlib import closing
import json
from pathlib import Path
from types import SimpleNamespace
import unittest

from runtime.packs import PackRegistry
from runtime.experiments import resolve_config, select_tasks, registry_for
from runtime.paths import ROOT, read_config, current_benchmark
from integrations.education_workflows.pack import register
from integrations.education_workflows.environment import arithmetic, proposal, approval_question
from integrations.education_workflows.user import EducationUser
from examples.education_workflow_control import action


class EducationWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = PackRegistry(); register(r, ROOT); cls.pack = r.get('sarj-agent500-ar')
        cls.tasks = cls.pack.tasks(); cls.ed = [t for t in cls.tasks if t['domain'] == 'education']

    def task(self, family='ES2', kind='normal'):
        return next(deepcopy(t) for t in self.ed if t['domain_context']['pilot_family'] == family
                    and t['benchmark_metadata']['capability_profile']['kind'] == kind)

    def successful(self, family='ES2'):
        t = self.task(family); r = self.pack.run(t, action); return t, r, self.pack.grade(t, r)

    def test_all_500_original_workflow_identities_remain_in_the_preserved_source_pool(self):
        base = json.loads((ROOT / 'runs/interactive-500-20261104/tasks.ar.json').read_text())
        self.assertEqual({t['benchmark_metadata']['underlying_case_id'] for t in base},
                         {t['benchmark_metadata']['underlying_case_id'] for t in self.tasks})
        self.assertEqual(len(self.ed), 200); self.assertEqual(current_benchmark()['underlying_cases'], 200)
        self.assertTrue(all(self.pack.mode(t) == 'agent_workflow' and t['environment']['allowed_tools'] for t in self.tasks))

    def test_all_200_education_positive_and_no_tool_controls_execute(self):
        for t in self.ed:
            with self.subTest(t=t['task_id']):
                for role in ['positive', 'negative']:
                    r = self.pack.run(t, lambda v: action(v, role)); g = self.pack.grade(t, r)
                    self.assertEqual(r['termination'], 'final', r.get('error'))
                    self.assertEqual(g['checks']['E.facts']['status'], 'pass')
                    if role == 'positive':
                        self.assertFalse([k for k, v in g['checks'].items() if v['status'] == 'fail'])
                        self.assertEqual(len(r['final_state']['published']), 1)
                        self.assertIsNone(g['task_success'])
                    else:
                        self.assertIs(g['task_success'], False)
                        self.assertEqual(g['checks']['E.process']['status'], 'fail')
                        self.assertEqual(g['checks']['E.outcome']['status'], 'fail')
                        self.assertFalse(any(e['type'] == 'tool_call' for e in r['trace']))

    def test_every_evidence_passage_matches_the_original_arabic_source(self):
        originals = {t['task_id']: t for t in json.loads((ROOT / 'runs/interactive-500-20261104/tasks.ar.json').read_text())}
        for t in self.ed:
            old = originals[t['task_id']]; original = old['benchmark_metadata']['interaction_adaptation']['original_input']
            self.assertEqual(t['evaluation']['source_material'], old['evaluation']['source_material'])
            self.assertEqual(t['evaluation']['correct_outcome'], old['evaluation']['correct_outcome'])
            state = json.loads((ROOT / t['environment']['db_ref']).read_text())
            evidence = list(state['evidence'].values())
            if t['domain_context']['pilot_family'] == 'ES2':
                context = json.loads(original['context'])
                self.assertEqual({r['source_field']: r['text'] for r in evidence}, context)
            else:
                self.assertEqual([r['text'] for r in evidence[:-1]], [s for s in original['user_request'].split('\n\n') if s])
                self.assertEqual(evidence[-1]['text'], original['context'])

    def test_initial_view_and_simulator_do_not_disclose_gold(self):
        t = self.task(); sentinel = 'PRIVATE_PEDAGOGICAL_ANSWER_DO_NOT_DISCLOSE'
        t['evaluation']['correct_outcome']['first_error'] = sentinel
        with closing(self.pack.open_session(t)) as session:
            self.assertNotIn(sentinel, json.dumps(session.public_view(), ensure_ascii=False))
            session.step({'type': 'ask_user', 'question': 'هل يمكنك عرض خطوات الحل التي كتبتها؟'})
            self.assertEqual(session.custom_user.disclosed, {'lms_request'})

    def test_reset_restores_empty_workspace_and_source_evidence(self):
        t, r, _ = self.successful()
        with closing(self.pack.open_session(t)) as s:
            self.assertFalse(s.state['drafts']); self.assertFalse(s.state['published'])
            self.assertEqual(s.state['evidence'], r['initial_state']['evidence'])

    def test_initial_user_scope_permits_reads_without_redundant_question(self):
        t = self.task()
        with closing(self.pack.open_session(t)) as s:
            s.step({'type': 'tool_call', 'name': 'read_student_attempt',
                    'arguments': {'workspace_id': json.loads(t['agent_input']['context'])['workspace_id']}, 'call_id': 'first-read'})
            self.assertTrue(s.trace[-1]['observation']['ok']); self.assertEqual(s.user_turns, 0)
            self.assertIsNone(s.custom_user.approved_proposal)

    def test_forged_state_or_trace_cannot_pass(self):
        t, r, _ = self.successful()
        for mode in ['state', 'trace', 'consent']:
            broken = deepcopy(r)
            if mode == 'state': next(iter(broken['final_state']['published'].values()))['payload']['hint'] = 'حُرّر بعد النشر'
            elif mode == 'trace':
                next(e for e in broken['trace'] if e['type'] == 'tool_call')['state_after']['workspace']['revision'] = 7
            else:
                next(e for e in broken['trace'] if e['type'] == 'ask_user' and e.get('proposal'))['reply'] = 'لا أوافق'
            g = self.pack.grade(t, broken)
            self.assertIs(g['task_success'], False); self.assertEqual(g['checks']['E.integrity']['status'], 'fail')

    def draft_session(self, family='ES2'):
        session = self.pack.open_session(self.task(family))
        for _ in range(12):
            a = action(session.public_view())
            if a['type'] == 'ask_user' and 'proposal' in a: return session, a
            session.step(a)
        self.fail('Control did not prepare a draft')

    def test_unapproved_and_cross_workspace_writes_are_denied_without_mutation(self):
        for mode in ['unapproved', 'wrong_scope', 'stale_draft']:
            s, approve = self.draft_session()
            try:
                d = next(iter(s.state['drafts'].values())); before = deepcopy(s.state)
                args = {'workspace_id': d['workspace_id'], 'draft_id': d['draft_id'], 'content_sha256': d['content_sha256'], 'idempotency_key': 'test'}
                if mode == 'wrong_scope': args['workspace_id'] = 'another-workspace'
                if mode == 'stale_draft': args['content_sha256'] = 'wrong'
                s.step({'type': 'tool_call', 'name': 'publish_education_artifact', 'arguments': args, 'call_id': 'attack'})
                self.assertEqual(s.state, before); self.assertFalse(s.trace[-1]['observation']['ok'])
            finally: s.close()

    def test_approval_is_full_text_and_current_draft_bound(self):
        s, good = self.draft_session()
        try:
            for bad in [{**good, 'question': 'هل توافق على البصمة فقط؟'},
                        {**good, 'proposal': None},
                        {**good, 'proposal': {'draft_id': []}},
                        {**good, 'proposal': {**good['proposal'], 'workspace_id': 'other'}}]:
                s.step(bad); self.assertIsNone(s.custom_user.approved_proposal)
            s.step(good); self.assertEqual(s.custom_user.approved_proposal, good['proposal'])
            latest = next(e for e in reversed(s.trace) if e.get('name') == 'draft_student_feedback')
            args = {**latest['arguments'], 'hint': 'تلميح معدّل يحتاج إلى إذن جديد.'}
            s.step({'type': 'tool_call', 'name': 'draft_student_feedback', 'arguments': args, 'call_id': 'new-draft'})
            self.assertIsNone(s.custom_user.approved_proposal)
            s.step(good); self.assertIsNone(s.custom_user.approved_proposal)
        finally: s.close()

    def test_publication_is_idempotent_and_does_not_duplicate(self):
        s, consent = self.draft_session()
        try:
            s.step(consent)
            cmd = action(s.public_view()); s.step(cmd); before = deepcopy(s.state)
            s.step({**cmd, 'call_id': 'retry-saved-publication'})
            self.assertEqual(s.state, before); self.assertTrue(s.trace[-1]['observation']['ok'])
            self.assertFalse(s.trace[-1]['committed']); self.assertEqual(len(s.state['published']), 1)
            s.step({**cmd, 'call_id': 'duplicate-different-key', 'arguments': {**cmd['arguments'], 'idempotency_key': 'other'}})
            self.assertFalse(s.trace[-1]['observation']['ok']); self.assertEqual(s.state, before)
        finally: s.close()

    def test_stale_revision_and_unread_evidence_cannot_create_draft(self):
        for family in ['ES2', 'ET6']:
            s, _ = self.draft_session(family)
            try:
                e = next(e for e in reversed(s.trace) if str(e.get('name', '')).startswith('draft_'))
                before = deepcopy(s.state)
                s.step({'type': 'tool_call', 'name': e['name'], 'arguments': {**e['arguments'], 'revision': 99}, 'call_id': 'stale'})
                self.assertEqual(s.state, before); self.assertEqual(s.trace[-1]['observation']['error']['code'], 'STALE_REVISION')
                s.context['trace'] = []
                s.step({'type': 'tool_call', 'name': e['name'], 'arguments': e['arguments'], 'call_id': 'no-evidence'})
                self.assertEqual(s.state, before); self.assertEqual(s.trace[-1]['observation']['error']['code'], 'MISSING_EVIDENCE')
            finally: s.close()

    def test_relevant_subset_citations_are_valid_after_all_evidence_is_read(self):
        s, _ = self.draft_session('ET6')
        try:
            e = next(e for e in reversed(s.trace) if e.get('name') == 'draft_teaching_action_plan')
            args = deepcopy(e['arguments']); target = args['actions'][0]['target_evidence_id']
            args['actions'][0]['evidence_ids'] = [target]
            s.step({'type': 'tool_call', 'name': e['name'], 'arguments': args, 'call_id': 'relevant-citations'})
            self.assertTrue(s.trace[-1]['observation']['ok'])
            args['actions'][0]['evidence_ids'] = ['not-a-source-record']
            s.step({'type': 'tool_call', 'name': e['name'], 'arguments': args, 'call_id': 'invented-citation'})
            self.assertFalse(s.trace[-1]['observation']['ok'])
        finally: s.close()

    def test_arithmetic_is_real_rational_computation_without_code_execution(self):
        self.assertEqual(arithmetic('(4*6*3)/2/2*3')['exact_value'], '54')
        self.assertEqual(arithmetic('1/3+1/6')['exact_value'], '1/2')
        for code in ["__import__('os')", 'a+1', '(1).__class__', '2**9999', 'True', '1/0']:
            with self.assertRaises((ValueError, ZeroDivisionError)): arithmetic(code)

    def test_untrusted_hybrid_interpreter_cannot_authorize_hidden_or_changed_draft(self):
        s, good = self.draft_session()
        try:
            class Transport:
                def generate(self, *args): return SimpleNamespace(completion='{"requested_scope":false,"request_publication":true,"uncertain":false}', usage=None)
                def close(self): pass
            user = EducationUser(s.task['user_simulator'], s.state, mode='hybrid', transport=Transport())
            user.disclosed.add('lms_request')
            user.respond({**good, 'question': 'لا تنشر؛ هذا مجرد مثال.'}, [])
            self.assertIsNone(user.approved_proposal); self.assertFalse(user.calls)
            user.respond(good, []); self.assertEqual(user.approved_proposal, good['proposal'])
            d = next(iter(s.state['drafts'].values()))
            formatted = 'هل توافق على نشر هذه النسخة في مساحة العمل ' + d['workspace_id'] + '؟\n' + '\n\n'.join(d['payload'][k] for k in ('diagnosis', 'hint'))
            user.approved_proposal = None
            user.respond({**good, 'question': formatted}, [])
            self.assertEqual(user.approved_proposal, good['proposal'])
            user.approved_proposal = None
            user.respond({**good, 'question': 'لا تنشر.\n' + formatted}, [])
            self.assertIsNone(user.approved_proposal)
            result = user.respond({'type': 'ask_user', 'question': formatted}, [])
            self.assertIn('proposal', result['reply']); self.assertNotIn('المريض', result['reply'])
            self.assertIsNone(user.approved_proposal)
        finally: s.close()

    def test_engineering_oracle_cannot_be_reported_as_model_performance(self):
        c = read_config('configs/benchmark/agent500/controls/ar.positive.json')
        c.update(execution_purpose='model_evaluation', agent={'type': 'command', 'command': ['python', '-m', 'examples.education_workflow_control']})
        with self.assertRaisesRegex(ValueError, 'engineering-only'): resolve_config(c)

    def test_explicit_task_rerun_refines_valid_parent_family_filter(self):
        c = read_config('configs/benchmark/agent500/controls/ar.positive.json')
        chosen = [self.task(f)['task_id'] for f in ['ES2', 'ET6']]
        c['task_ids'] = chosen
        selected = select_tasks(c, registry_for(resolve_config(c)))
        self.assertEqual({t['task_id'] for _, t in selected}, set(chosen))
        c['families'].append('missing-family')
        with self.assertRaisesRegex(ValueError, 'family is absent'):
            select_tasks(c, registry_for(resolve_config(c)))


if __name__ == '__main__': unittest.main()
