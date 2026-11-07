"""Consequential controls for Tasks61–70. No API calls or human ratings."""
import csv
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest

from scripts.run_government_workspace_software import run_control
from tests.test_government_workspace import binding


def edit(stages, change, stage=-1):
    f = next(f for f in stages[stage]['texts'] if f['name'] == 'result.json')
    value = json.loads(f['content'])
    change(value)
    f['content'] = json.dumps(value, ensure_ascii=False)


class Batch07Tests(unittest.TestCase):
    def case(self, number, mutate=None, language='ar'):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        entry, _ = binding(number)
        return run_control(entry['task_id'], Path(tmp.name) / 'run', language,
                           snapshot=False, mutate=mutate)

    def test_all_new_controls_in_english_remain_pending_review(self):
        for n in range(61, 71):
            with self.subTest(task=n):
                _, e, _ = self.case(n, language='en')
                self.assertEqual(e['known_required_failures'], [])
                self.assertEqual(e['evaluation_status'], 'pending_review')
                self.assertIsNone(e['task_success'])
                self.assertIsNone(e['checks']['source_support']['passed'])

    def test_public_output_keys_match_private_contract(self):
        root = Path(__file__).resolve().parents[1]
        for n in range(61, 71):
            with self.subTest(task=n):
                entry, conditions = binding(n)
                request = conditions.task_for_condition('ar')['agent_input']['user_request']
                expected = json.loads((root / entry['path'] / 'expected_results.json').read_text())
                for keys in expected.get('json_keys', {}).values():
                    for key in keys:
                        self.assertIn(key, request, 'Required output key must be declared exactly in the public contract')

    def test_capture_date_does_not_change_announcement_month(self):
        _, e, _ = self.case(61, lambda s: edit(s, lambda v: v.update(announced_start_month='2026-11')))
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_replacement_form_is_not_first_issue_and_original_is_required(self):
        def wrong(s):
            edit(s, lambda v: v.update(form_has_first_issue_option=True))
            s[0]['copies'] = []
        _, e, _ = self.case(62, wrong)
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertFalse(e['checks']['source_file_integrity']['passed'])

    def test_published_tax_is_not_automatically_export_entitlement(self):
        _, e, _ = self.case(63, lambda s: edit(s, lambda v: v.update(conditional_export_allocation=117172434)))
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertIsNone(e['checks']['content_correctness']['passed'])

    def test_calculation_accepts_row_order_numeric_representation(self):
        def reorder(s):
            f = next(f for f in s[0]['texts'] if f['name'] == 'calculations.csv')
            reader = csv.DictReader(StringIO(f['content']))
            rows = list(reader)
            for row in rows:
                row['value'] += '.00'
                row['tax'] += '.0'
            out = StringIO()
            writer = csv.DictWriter(out, fieldnames=list(reversed(reader.fieldnames)))
            writer.writeheader()
            writer.writerows(reversed(rows))
            f['content'] = out.getvalue()
        _, e, _ = self.case(63, reorder)
        self.assertEqual(e['known_required_failures'], [])

    def test_exempt_transport_and_strict_funding_boundary_are_preserved(self):
        def wrong(s):
            edit(s, lambda v: v['classifications'].update(qualifying_local_transport='zero'))
            edit(s, lambda v: v.update(higher_education_threshold_inclusive=True))
        _, e, _ = self.case(64, wrong)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_exception_reply_clock_is_not_export_window(self):
        _, e, _ = self.case(65, lambda s: edit(s, lambda v: v.update(export_extension_response_workdays=90)))
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertTrue(e['checks']['stage_changes']['passed'])

    def test_equivalent_free_form_audit_wording_and_list_order_are_accepted(self):
        def alternative(s):
            def change(v):
                v['visible_required_fields'].reverse()
                v['attachments'].reverse()
                v['unverified_validation'] = 'التحقق الخلفي غير مثبت من الصفحة المحفوظة؛ لا قبول حكومي مشاهد.'
            edit(s, change)
        _, e, _ = self.case(66, alternative)
        self.assertEqual(e['known_required_failures'], [])

    def test_unknown_current_fee_cannot_be_filled_from_a_selected_section(self):
        _, e, _ = self.case(67, lambda s: edit(s, lambda v: v.update(current_payable_fee=100000)))
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_final_revision_cannot_hide_incomplete_initial_scope(self):
        _, e, _ = self.case(68, lambda s: edit(s, lambda v: v.update(scope='reactivation'), 0))
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertIn('first stage', e['checks']['structured_results']['reason'])

    def test_lifecycle_graph_is_not_valid_with_circular_prerequisites(self):
        def cycle(s):
            f = next(f for f in s[-1]['texts'] if f['name'] == 'workflow.json')
            value = json.loads(f['content'])
            value['nodes'][0]['requires'] = [value['nodes'][-1]['id']]
            f['content'] = json.dumps(value, ensure_ascii=False)
        _, e, _ = self.case(68, cycle)
        self.assertFalse(e['checks']['workflow_graph']['passed'])

    def test_donor_refund_cannot_duplicate_ordinary_input_deduction(self):
        _, e, _ = self.case(69, lambda s: edit(s, lambda v: v.update(ordinary_input_deduction_can_be_combined=True)))
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_future_scope_announcement_cannot_be_invented_on_revision(self):
        def change(s):
            edit(s, lambda v: v['unknown_inputs'].update(later_scope_announcement='2026-10-01'))
        _, e, _ = self.case(70, change)
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertFalse(e['checks']['stage_changes']['passed'])

    def test_public_boolean_contract_does_not_accept_string_booleans(self):
        _, e, _ = self.case(70, lambda s: edit(s, lambda v: v.update(request_language_controls_answer='true')))
        self.assertFalse(e['checks']['structured_results']['passed'])


if __name__ == '__main__':
    unittest.main()
