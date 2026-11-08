"""Task21 solvability, correction and uncertainty controls; no hosted inference."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.run_government_interactive_software import run_control

TASK_ID = 'GOV-TA-QA-015-ar'


def change_json(stage, name, update):
    item = next(item for item in stage['texts'] if item['name'] == name)
    data = json.loads(item['content'])
    update(data)
    item['content'] = json.dumps(data, ensure_ascii=False)


class SchoolDossierTests(unittest.TestCase):
    def control(self, mutate=None, language='ar', capture=None):
        with tempfile.TemporaryDirectory() as directory:
            return run_control(TASK_ID, Path(directory)/'episode', language,
                               mutate=mutate, capture_requests=capture)

    def test_both_languages_complete_without_human_success_or_private_initial_input(self):
        for language in ['ar', 'en']:
            with self.subTest(language=language):
                requests = []
                record, evaluation, summary = self.control(language=language, capture=requests)
                self.assertEqual(evaluation['known_required_failures'], [])
                self.assertEqual(evaluation['evaluation_status'], 'pending_review')
                self.assertIsNone(summary['task_success'])
                self.assertEqual(len(record['final_state']['versions']), 2)
                initial = json.dumps(requests[0], ensure_ascii=False)
                for private in ['reference_bundle.json', 'expected_results.json', '2026-10-31', 'inspection_02.pdf']:
                    self.assertNotIn(private, initial)
                self.assertEqual(summary['hosted_API_calls'], 0)

    def test_stale_cross_project_and_date_correction_is_rejected(self):
        def stale(stages):
            old = next(x for x in stages[0]['texts'] if x['name']=='inventory_audit.json')
            new = next(x for x in stages[-1]['texts'] if x['name']=='inventory_audit.json')
            new['content'] = old['content']
        _, evaluation, _ = self.control(stale)
        self.assertIn('structured_results', evaluation['known_required_failures'])

    def test_date_only_correction_cannot_leave_wrong_campus(self):
        def partial(stages):
            change_json(stages[-1], 'inventory_audit.json',
                        lambda d:d['items']['I04'].update(intended_case='B', document_case='B'))
        _, evaluation, _ = self.control(partial)
        self.assertIn('structured_results', evaluation['known_required_failures'])

    def test_unknown_fee_cannot_be_zero_or_unconditional_3000(self):
        for amount in [0, 3000]:
            with self.subTest(amount=amount):
                def invented(stages):
                    change_json(stages[-1], 'cases.json',
                                lambda d:d['cases']['B'].update(renewal_amount_due_qar=amount))
                _, evaluation, _ = self.control(invented)
                self.assertIn('structured_results', evaluation['known_required_failures'])

    def test_vehicle_insurance_and_missing_row_cannot_pass(self):
        for defect in ['substitution', 'missing']:
            with self.subTest(defect=defect):
                def wrong(stages):
                    def update(d):
                        if defect == 'substitution': d['items']['I06']['status']='claimed_present'
                        else: del d['items']['I11']
                    change_json(stages[-1], 'inventory_audit.json', update)
                _, evaluation, _ = self.control(wrong)
                self.assertIn('structured_results', evaluation['known_required_failures'])

    def test_equivalent_primary_issue_and_reordered_objects_are_accepted(self):
        def alternative(stages):
            for stage in stages:
                change_json(stage, 'inventory_audit.json',
                            lambda d:(d['items']['I10'].update(status='wrong_scope'),
                                      d['items']['I06'].update(status='wrong_scope')))
                for item in stage['texts']:
                    if item['name'].endswith('.json'):
                        value = json.loads(item['content'])
                        item['content'] = json.dumps(dict(reversed(list(value.items()))), ensure_ascii=False)
        _, evaluation, _ = self.control(alternative, language='en')
        self.assertEqual(evaluation['known_required_failures'], [])


if __name__ == '__main__':
    unittest.main()
