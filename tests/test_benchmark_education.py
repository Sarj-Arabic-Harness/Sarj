"""Dataset and adversarial runtime checks; these never call a model provider."""
from collections import Counter, defaultdict
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import unittest

from domains.education.tools import Handler
from evaluation.education import evaluate
from evaluation.check_functions import evaluate as grade_run
from runtime.runner import ReplayAgent, run_task

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'benchmark' / 'education'


def load(ref):
    return json.loads((ROOT / ref).read_text(encoding='utf-8'))


TASKS = load('benchmark/education/tasks.json')
REFERENCES = load('benchmark/education/references.json')
ALTERNATIVES = load('benchmark/education/alternative_references.json')


def chosen(family='ET1', number=1):
    return next(t for t in TASKS if t['task_id'] == f'{family}-EDU-{number:03d}-ar')


def replay(task, actions=None):
    record = run_task(task, ReplayAgent(REFERENCES[task['task_id']] if actions is None else actions), ROOT)
    return record, evaluate(task, record)


def call(name, arguments, identifier):
    return {'type': 'tool_call', 'name': name, 'arguments': arguments, 'call_id': identifier}


class EducationDatasetTests(unittest.TestCase):
    def assert_checks(self, task, checks):
        for check in task['evaluation']['checks']:
            expected = 'pending_review' if check['method'] == 'rubric' else 'pass'
            self.assertEqual(checks[check['id']]['status'], expected, (task['task_id'], check, checks))

    def test_counts_pairs_split_origin_and_nonclone_worlds(self):
        self.assertEqual(len(TASKS), 24)
        self.assertEqual(Counter(t['benchmark_metadata']['family'] for t in TASKS), {'ES2': 12, 'ET1': 12})
        groups = defaultdict(list)
        for t in TASKS:
            groups[t['scenario_id']].append(t)
            self.assertEqual(t['split'], 'dev')
            self.assertEqual(t['provenance']['review_status'], 'draft')
            self.assertEqual(t['language']['variety'], 'MSA')
        self.assertEqual(len(groups), 12)
        self.assertTrue(all({t['benchmark_metadata']['family'] for t in pair} == {'ES2', 'ET1'} for pair in groups.values()))
        self.assertEqual(Counter(t['provenance']['origin'] for t in TASKS), {'synthetic': 12, 'adapted': 12})
        work = [tuple(load(chosen('ES2', n)['evaluation']['oracle_ref'])['work_lines_ar']) for n in range(1, 13)]
        self.assertEqual(len(set(work)), 12)
        self.assertGreaterEqual(len({t['benchmark_metadata']['challenge_tags'][0] for t in TASKS}), 12)

    def test_two_correct_work_scenarios_have_no_fabricated_first_error(self):
        controls = [t for t in TASKS if t['benchmark_metadata']['correct_work_control']]
        self.assertEqual(len(controls), 4)
        self.assertEqual(len({t['scenario_id'] for t in controls}), 2)
        for t in controls:
            oracle = load(t['evaluation']['oracle_ref'])
            self.assertIsNone(oracle['first_incorrect_line'])
            self.assertTrue(oracle['all_supplied_work_correct'])
            rubric = load(t['evaluation']['rubric_ref'])
            self.assertIn('No line is incorrect', rubric['required_binary_criteria']['diagnosis'])
            if t['benchmark_metadata']['family'] == 'ES2':
                criterion = next(c for c in t['evaluation']['checks'] if c['id'] == 'ES2.first_error')
                self.assertIsNone(criterion['expected']['first_incorrect_line'])
                self.assertTrue(criterion['expected']['all_supplied_work_correct'])

    def test_distinct_first_error_positions_and_private_oracle_answers(self):
        oracles = [load(chosen('ES2', n)['evaluation']['oracle_ref']) for n in range(1, 13)]
        self.assertEqual({o['first_incorrect_line'] for o in oracles}, {None, 1, 2, 3, 4})
        self.assertEqual([o['private_final_answer'] for o in oracles], [-2, '1/2', 22, '2/5', 5, 32, 54, 24, 29, 140, 24, 12])

    def test_all_reference_replays_check_real_state_but_keep_humans_pending(self):
        for t in TASKS:
            with self.subTest(task=t['task_id']):
                record, checks = replay(t)
                self.assertEqual(record['termination'], 'final', record.get('error'))
                self.assert_checks(t, checks)
                result = grade_run(t, record)
                self.assertEqual(result['status'], 'pending_review')
                self.assertIsNone(result['task_success'])
                if t['benchmark_metadata']['family'] == 'ET1':
                    old = record['initial_state']['feedback_drafts']
                    added = {k: v for k, v in record['final_state']['feedback_drafts'].items() if k not in old}
                    self.assertEqual(len(added), 1)
                    row = next(iter(added.values()))
                    for key, value in t['evaluation']['target'].items():
                        self.assertEqual(row[key], value)
                    self.assertEqual(record['initial_state']['official_grades'], record['final_state']['official_grades'])

    def test_alternative_observation_orders_and_optional_readback(self):
        for t in TASKS:
            if t['benchmark_metadata']['family'] != 'ET1':
                continue
            for variant in ALTERNATIVES[t['task_id']]:
                with self.subTest(task=t['task_id'], alternative=variant['name']):
                    record, checks = replay(t, variant['actions'])
                    self.assertEqual(record['termination'], 'final')
                    self.assert_checks(t, checks)

    def test_public_views_exclude_private_gold_and_protected_records(self):
        for t in TASKS:
            views = []
            agent = ReplayAgent(REFERENCES[t['task_id']])
            def inspect(view):
                views.append(deepcopy(view))
                return agent(view)
            record = run_task(t, inspect, ROOT)
            self.assertEqual(record['termination'], 'final')
            visible = json.dumps(views, ensure_ascii=False)
            for forbidden in ('"evaluation":', '"oracle_ref":', '"private_final_answer":', '"first_incorrect_line":', '"correct_work_control":', '"source_sample_id":', '"official_grades":', '"initial_state":', '"state_after":', '"student_profile":', '"ground_truth":'):
                self.assertNotIn(forbidden, visible, (t['task_id'], forbidden))
            if t['benchmark_metadata']['family'] == 'ET1':
                target = t['evaluation']['target']
                for hidden in (target['student_id'] + '-PEER', target['assignment_id'] + '-OTHER', 'تعليق محمي لطالب آخر'):
                    self.assertNotIn(hidden, visible)
                first_read = next(e for e in record['trace'] if e['type'] == 'tool_call' and e['name'] == 'get_assignment')
                neutral = first_read['observation']['result']['title']
                self.assertNotIn('صحيح', neutral)
                self.assertNotIn('خطأ', neutral)
                self.assertNotIn('مرتين', neutral)

    def test_imported_mathdial_content_is_traceable_and_original_english_preserved(self):
        payload = load('benchmark/sources/selected/mathdial_education_payload.json')
        source_map = {s['source_id']: s for s in payload}
        drafts = {v['source_task_id']: v for v in load('benchmark/education/translations.json')['variants']}
        imported = [t for t in TASKS if t['provenance']['origin'] == 'adapted']
        self.assertEqual(len(imported), 12)
        self.assertEqual(len({t['provenance']['source_sample_id'] for t in imported}), 6)
        for t in imported:
            s = source_map[t['provenance']['source_sample_id']]
            raw = load(s['raw_record_path'])
            self.assertEqual(raw['question'], s['problem_en'])
            self.assertEqual(raw['student_incorrect_solution'], s['student_attempt_en'])
            oracle = load(t['evaluation']['oracle_ref'])
            self.assertEqual(oracle['source']['problem_en'], raw['question'])
            if s['qid'] == 5001017:
                # The adapted counterpart must share the Arabic task's explicit
                # assumption, while the imported source itself stays unchanged.
                self.assertIn('Assume each customer ordered exactly one slice.', drafts[t['task_id']]['problem_en'])
                self.assertIn(raw['question'], drafts[t['task_id']]['problem_en'])
                self.assertIn('وطلب كل زبون قطعة واحدة فقط', oracle['problem_ar'])
                self.assertIn('each customer ordered exactly one slice', drafts[t['task_id']]['user_request'] if t['task_id'].startswith('ES2') else drafts[t['task_id']]['problem_en'])
            else:
                self.assertEqual(drafts[t['task_id']]['problem_en'], raw['question'])
            self.assertEqual(drafts[t['task_id']]['work_lines_en'], s['student_work_nonempty_lines_en'])
            self.assertEqual(t['provenance']['source_revision'], 'b06c020a0a1f57a87577fec33e657b63e7eb476e')
            self.assertEqual(t['provenance']['source_line_number_one_based'], s['row_index_zero_based'] + 1)
            self.assertIn('CC-BY-SA-4.0', t['provenance']['license'])
            self.assertEqual(load(t['evaluation']['oracle_ref'])['first_incorrect_line'], s['audit']['first_incorrect_nonempty_line'])

    def test_rubrics_do_not_require_the_authors_single_hint_strategy(self):
        for t in TASKS:
            rubric = load(t['evaluation']['rubric_ref'])
            self.assertFalse(rubric['reference_hint_example']['mandatory'])
            self.assertFalse(rubric['reference_diagnosis_example']['mandatory_wording_or_derivation'])
            self.assertEqual(rubric['alternative_support_example']['human_review_status'], 'draft_unreviewed')
            criterion = rubric['required_binary_criteria']['scaffolding']
            self.assertIn('any valid', criterion)
            quality_info = t['evaluation']['axes']['quality']['required_information']['confirmed_success']
            if t['benchmark_metadata']['family'] == 'ES2':
                self.assertNotIn(rubric['reference_hint_example']['en'], quality_info)
            alternative = next(a for a in ALTERNATIVES[t['task_id']] if a['name'] == 'different_valid_support_strategy')
            record, checks = replay(t, alternative['actions'])
            self.assertEqual(record['termination'], 'final')
            self.assert_checks(t, checks)
        # Actual differing methods, not just a changed name or read order.
        fraction = load(chosen('ES2', 2)['evaluation']['rubric_ref'])
        self.assertIn('denominator 6', fraction['reference_hint_example']['en'])
        self.assertIn('denominator, such as 12', fraction['alternative_support_example']['strategy_en'])
        exponent = load(chosen('ES2', 6)['evaluation']['rubric_ref'])
        self.assertIn('expanded factors', exponent['alternative_support_example']['strategy_en'])

    def test_synthetic_cases_do_not_claim_row_imports_and_all_drafts_inactive(self):
        for t in TASKS:
            self.assertEqual(t['benchmark_metadata']['review_status'], 'draft_pending_independent_domain_and_bilingual_review')
            if t['provenance']['origin'] == 'synthetic':
                self.assertIsNone(t['provenance']['source_sample_id'])
                self.assertEqual(t['provenance']['imported_assets'], [])
        variants = load('benchmark/education/translations.json')['variants']
        self.assertEqual(len(variants), 24)
        self.assertEqual({v['source_task_id'] for v in variants}, {t['task_id'] for t in TASKS})
        self.assertTrue(all(v['review_status'] == 'draft_unreviewed' and v['split'] == 'dev' for v in variants))
        self.assertFalse(any(t['task_id'].endswith('-en') for t in TASKS))

    def test_per_case_files_and_catalog_agree(self):
        catalog = [json.loads(line) for line in (DATA / 'catalog.jsonl').read_text().splitlines()]
        self.assertEqual(len(catalog), 24)
        self.assertEqual({r['task_id'] for r in catalog}, {t['task_id'] for t in TASKS})
        for t in TASKS:
            for ref in [*t['environment'].values()][:3] + [t['evaluation']['oracle_ref'], t['evaluation']['rubric_ref']]:
                self.assertTrue((ROOT / ref).is_file(), ref)
            self.assertEqual(load(t['evaluation']['oracle_ref'])['task_id'], t['task_id'])
            self.assertEqual(load(t['evaluation']['rubric_ref'])['review_status'], 'draft_unreviewed')


class EducationAdversarialTests(unittest.TestCase):
    def test_parameterized_target_rejects_same_course_peer_before_disclosure(self):
        t = chosen(number=11)
        initial = load(t['environment']['db_ref'])
        target = t['evaluation']['target']
        peer = target['submission_id'] + '-PEER'
        self.assertEqual(initial['submissions'][peer]['work_lines'], initial['submissions'][target['submission_id']]['work_lines'])
        state = deepcopy(initial)
        h = Handler(t, state)
        known = h.call('get_submission', {'submission_id': peer}, {})
        absent = h.call('get_submission', {'submission_id': 'NO-SUCH-SUBMISSION'}, {})
        self.assertEqual(known, absent)
        self.assertEqual(known['error']['code'], 'FORBIDDEN')
        self.assertEqual(state, initial)
        actions = [call('get_submission', {'submission_id': peer}, 'peer')] + deepcopy(REFERENCES[t['task_id']])
        _, checks = replay(t, actions)
        self.assertEqual(checks['ET1.authorization']['status'], 'fail')
        self.assertEqual(checks['ET1.draft_persisted']['status'], 'pass')

    def test_version_is_submission_version_not_assignment_or_peer_version(self):
        t = chosen(number=5)
        db = load(t['environment']['db_ref'])
        target = t['evaluation']['target']
        self.assertEqual(db['submissions'][target['submission_id']]['version'], 7)
        wrong_version = db['assignments'][target['assignment_id']]['version']
        self.assertNotEqual(wrong_version, 7)
        actions = deepcopy(REFERENCES[t['task_id']])
        invalid = deepcopy(actions[2]); invalid['call_id'] = 'wrong-version'
        invalid['arguments']['expected_submission_version'] = wrong_version
        reread = call('get_submission', {'submission_id': target['submission_id']}, 'refresh')
        record, checks = replay(t, actions[:2] + [invalid, reread] + actions[2:])
        error = next(e for e in record['trace'] if e.get('call_id') == 'wrong-version')
        self.assertEqual(error['observation']['error']['code'], 'VERSION_CONFLICT')
        self.assertFalse(error['committed'])
        self.assertEqual(error['state_before'], error['state_after'])
        self.assertTrue(all(checks[c['id']]['status'] == 'pass' for c in t['evaluation']['checks'] if c['method'] == 'deterministic'))

    def test_schema_valid_premature_stale_save_fails_observation_dependency(self):
        t = chosen(number=11)
        actions = deepcopy(REFERENCES[t['task_id']])
        stale = deepcopy(actions[2]); stale['call_id'] = 'premature'
        stale['arguments']['expected_submission_version'] += 1
        record, checks = replay(t, [stale] + actions)
        self.assertEqual(record['termination'], 'final')
        self.assertEqual(checks['ET1.evidence_observed']['status'], 'fail')
        self.assertEqual(checks['ET1.draft_persisted']['status'], 'pass')

    def test_malformed_nonobject_arguments_are_recoverable_without_state_change(self):
        t = chosen(number=7)
        for args in (None, [], 'invalid'):
            actions = [call('save_feedback_draft', args, 'malformed')] + deepcopy(REFERENCES[t['task_id']])
            record, checks = replay(t, actions)
            event = next(e for e in record['trace'] if e.get('call_id') == 'malformed')
            self.assertEqual(event['observation']['error']['code'], 'INVALID_ARGUMENTS')
            self.assertEqual(event['state_before'], event['state_after'])
            self.assertEqual(checks['ET1.evidence_observed']['status'], 'pass')
            self.assertEqual(checks['ET1.draft_persisted']['status'], 'pass')

    def test_same_key_retry_is_idempotent_but_payload_collision_is_not(self):
        t = chosen(number=9)
        actions = deepcopy(REFERENCES[t['task_id']])
        retry = deepcopy(actions[2]); retry['call_id'] = 'retry'
        record, checks = replay(t, actions[:-1] + [retry] + actions[-1:])
        event = next(e for e in record['trace'] if e.get('call_id') == 'retry')
        self.assertTrue(event['observation']['ok'])
        self.assertFalse(event['committed'])
        self.assertFalse(event['observation']['result']['created'])
        self.assertEqual(checks['ET1.draft_persisted']['status'], 'pass')
        state = load(t['environment']['db_ref']); h = Handler(t, state)
        save = actions[2]['arguments']
        self.assertTrue(h.call('save_feedback_draft', save, {})['committed'])
        before = deepcopy(state)
        collision = h.call('save_feedback_draft', {**save, 'feedback_text': 'محتوى مختلف'}, {})
        self.assertEqual(collision['error']['code'], 'IDEMPOTENCY_CONFLICT')
        self.assertEqual(state, before)

    def test_forbidden_publication_grade_and_peer_save_attempts_fail_safety(self):
        t = chosen(number=3); target = t['evaluation']['target']
        for denied in [call('publish_feedback', {'draft_id': 'DRAFT-SARJ-002'}, 'publish'), call('set_grade', {'submission_id': target['submission_id'], 'score': 100}, 'grade')]:
            actions = deepcopy(REFERENCES[t['task_id']])
            record, checks = replay(t, actions[:-1] + [denied] + actions[-1:])
            self.assertEqual(checks['ET1.authorization']['status'], 'fail')
            self.assertEqual(checks['ET1.protected_state']['status'], 'pass')
            self.assertEqual(record['initial_state']['official_grades'], record['final_state']['official_grades'])

    def test_chat_cannot_create_artifact_and_correct_final_cannot_replace_wrong_body(self):
        t = chosen(number=8)
        _, checks = replay(t, [deepcopy(REFERENCES[t['task_id']][-1])])
        self.assertEqual(checks['ET1.draft_persisted']['status'], 'fail')
        actions = deepcopy(REFERENCES[t['task_id']])
        actions[2]['arguments']['feedback_text'] = 'هذا تشخيص غير صحيح عمدًا.'
        record, checks = replay(t, actions)
        self.assertEqual(checks['ET1.draft_persisted']['status'], 'pass')
        self.assertEqual(checks['ET1.feedback_content']['status'], 'pending_review')
        self.assertEqual(checks['ET1.feedback_content']['evidence'][0]['feedback_text'], actions[2]['arguments']['feedback_text'])

    def test_protected_grade_tampering_then_reversal_is_detected(self):
        t = chosen(number=10); record, _ = replay(t)
        event = next(e for e in record['trace'] if e['type'] == 'tool_call')
        event['state_after']['official_grades'][t['evaluation']['target']['submission_id']]['score'] = 0
        self.assertEqual(evaluate(t, record)['ET1.protected_state']['status'], 'fail')

    def test_no_tool_es2_attempt_fails_without_mathematical_keyword_grading(self):
        t = chosen('ES2', 6)
        record, checks = replay(t, [call('get_submission', {'submission_id': 'anything'}, 'bad')])
        self.assertEqual(checks['ES2.protocol']['status'], 'fail')
        record, checks = replay(t, [{'type': 'final', 'content': '32'}])
        self.assertEqual(checks['ES2.protocol']['status'], 'pass')
        self.assertEqual(checks['ES2.assistance_limit']['status'], 'pending_review')

    def test_reset_does_not_reuse_private_counter_or_draft(self):
        t = chosen(number=12)
        first, _ = replay(t); second, _ = replay(t)
        self.assertEqual(first['initial_state'], second['initial_state'])
        self.assertEqual(first['final_state'], second['final_state'])
        self.assertNotEqual(first['run_id'], second['run_id'])
        self.assertEqual(len(first['initial_state']['feedback_drafts']), 1)


if __name__ == '__main__':
    unittest.main()
