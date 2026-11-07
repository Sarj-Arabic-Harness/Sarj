"""Consequential failure controls for Tasks 51–60; no API or human ratings."""
import csv
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest

from scripts.run_government_workspace_software import run_control
from scripts.build_government_corpus import extract

ROOT = Path(__file__).resolve().parents[1]


def edit(stages, change, stage=-1):
    artifact = next(f for f in stages[stage]['texts'] if f['name'] == 'result.json')
    value = json.loads(artifact['content'])
    change(value)
    artifact['content'] = json.dumps(value, ensure_ascii=False)


class Batch06Tests(unittest.TestCase):
    def run_case(self, task, mutate=None, language='ar'):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return run_control(task, Path(tmp.name) / 'run', language=language,
                           snapshot=False, mutate=mutate)

    def test_export_transfer_fee_is_not_automatic(self):
        def change(stages):
            edit(stages, lambda v: v['fees'].update(transfer_is_automatic_export_charge=True))
        _, e, _ = self.run_case('GOV-TA-KW-005-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_original_pdf_cannot_be_replaced_by_a_text_summary(self):
        def change(stages):
            stages[0]['copies'] = []
            stages[0]['texts'].append({'name': 'form_summary.txt', 'content': 'ملخص النموذج'})
        _, e, _ = self.run_case('GOV-TA-KW-005-ar', change)
        self.assertFalse(e['checks']['source_file_integrity']['passed'])

    def test_overseas_revision_cannot_keep_domestic_inspection(self):
        def change(stages):
            edit(stages, lambda v: v.update(inspection_timing='during_renewal'))
        _, e, _ = self.run_case('GOV-TA-KW-006-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_first_stage_is_checked_even_with_correct_final(self):
        def change(stages):
            edit(stages, lambda v: v['linked_form'].update(renewal_form_confirmed=True), 0)
        _, e, _ = self.run_case('GOV-TA-KW-006-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertIn('first stage', e['checks']['structured_results']['reason'])

    def test_certificate_csv_accepts_equivalent_order_but_rejects_missing_fee(self):
        def change(wrong):
            def mutate(stages):
                f = next(f for f in stages[0]['texts'] if f['name'] == 'calculations.csv')
                reader = csv.DictReader(StringIO(f['content']))
                rows = list(reader)
                if wrong:
                    rows[0]['electronic_total_aed'] = '500'
                else:
                    for row in rows:
                        row['electronic_total_aed'] += '.0'
                out = StringIO()
                writer = csv.DictWriter(out, fieldnames=list(reversed(reader.fieldnames)))
                writer.writeheader()
                writer.writerows(reversed(rows))
                f['content'] = out.getvalue()
            return mutate
        _, good, _ = self.run_case('GOV-TA-AE-009-ar', change(False))
        self.assertEqual(good['known_required_failures'], [])
        _, bad, _ = self.run_case('GOV-TA-AE-009-ar', change(True))
        self.assertFalse(bad['checks']['structured_results']['passed'])
        self.assertIsNone(good['checks']['source_support']['passed'])

    def test_old_guide_does_not_override_current_payment_requirement(self):
        def change(stages):
            edit(stages, lambda v: v['fees'].update(prepaid_before_submission=False))
        _, e, _ = self.run_case('GOV-TA-AE-009-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_mosque_revision_drops_construction_verification_clock(self):
        def change(stages):
            edit(stages, lambda v: v.update(verification_workdays=15))
        _, e, _ = self.run_case('GOV-TA-AE-010-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_closure_clock_is_not_investigation_duration(self):
        def change(stages):
            edit(stages, lambda v: v['professional_investigation'].update(published_days=90))
        _, e, _ = self.run_case('GOV-TA-QA-007-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_companion_addition_cannot_inherit_unpublished_age_rule(self):
        def change(stages):
            edit(stages, lambda v: v.update(published_min_age=18))
        _, e, _ = self.run_case('GOV-TA-QA-008-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertIsNone(e['checks']['content_correctness']['passed'])

    def test_revision_cannot_invent_an_unchanged_patient_record(self):
        def change(stages):
            edit(stages, lambda v: v['unknown_inputs'].update(age=30), 0)
        _, e, _ = self.run_case('GOV-TA-QA-008-ar', change)
        self.assertFalse(e['checks']['stage_changes']['passed'])

    def test_guarantee_is_not_a_fixed_issuance_fee(self):
        def change(stages):
            edit(stages, lambda v: v['lost'].update(first_issue_fee_jod=625))
        _, e, _ = self.run_case('GOV-TA-JO-008-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_archive_delay_is_not_invented_when_identifiers_are_missing(self):
        def change(stages):
            edit(stages, lambda v: v['archive_copy'].update(without_number_and_date_minutes=15))
        _, e, _ = self.run_case('GOV-TA-LB-009-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_group_approval_is_not_immediate_effect(self):
        def change(stages):
            edit(stages, lambda v: v.update(group_effective_month_offset=0))
        _, e, _ = self.run_case('GOV-TA-SA-007-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_payment_receipt_is_not_clearance(self):
        def change(stages):
            edit(stages, lambda v: v['clearance_rules'].update(payment_alone_sufficient=True))
        _, e, _ = self.run_case('GOV-TA-EG-007-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_actual_uncertain_save_is_confirmed_without_duplicate_commit(self):
        record, e, _ = self.run_case('GOV-TA-EG-007-ar', language='en')
        self.assertEqual(len(record['final_state']['versions']), 1)
        self.assertTrue(e['checks']['stage_changes']['passed'])
        self.assertIsNone(e['task_success'])
        self.assertEqual(sum(row['kind'] == 'tool_result' and
                             row['payload']['result'] == {'status': 'outcome_unknown'}
                             for row in record['trace']), 1)

    def test_cycle_fails_but_alternate_node_order_is_accepted(self):
        def change(cycle):
            def mutate(stages):
                def graph(v):
                    if cycle:
                        v['nodes'][0]['requires'] = [v['nodes'][-1]['id']]
                    else:
                        v['nodes'].reverse()
                edit(stages, graph)
            return mutate
        _, bad, _ = self.run_case('GOV-TA-JO-008-ar', change(True))
        self.assertFalse(bad['checks']['workflow_graph']['passed'])
        _, good, _ = self.run_case('GOV-TA-JO-008-ar', change(False))
        self.assertTrue(good['checks']['workflow_graph']['passed'])
        self.assertIsNone(good['checks']['content_correctness']['passed'])

    def test_reimbursement_list_allows_equivalent_wording_and_order(self):
        def change(stages):
            edit(stages, lambda v: v['reimbursement'].update(documents=[
                'شهادة آيبان باسم المريض أو مفوضه الرسمي',
                'أصول فواتير العلاج وتذاكر السفر',
                'جواز سفر المريض وجوازات المرافقين',
                'بيان حركات السفر من مطراش', 'تقرير طبي']), 0)
        _, e, _ = self.run_case('GOV-TA-QA-008-ar', change)
        self.assertTrue(e['checks']['structured_results']['passed'])
        self.assertIsNone(e['checks']['content_correctness']['passed'])
        self.assertIsNone(e['task_success'])

    def test_first_stage_companion_clock_still_requires_source_value(self):
        def change(stages):
            edit(stages, lambda v: v.update(published_days=18), 0)
        _, e, _ = self.run_case('GOV-TA-QA-008-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_verification_identifiers_allow_equivalent_wording_and_order(self):
        def change(stages):
            edit(stages, lambda v: v['verification'].update(identifier_options=[
                'رقم شهادة التسجيل في ضريبة القيمة المضافة',
                'رقم السجل التجاري', 'رقم التسجيل الضريبي']), 0)
        _, e, _ = self.run_case('GOV-TA-SA-007-ar', change)
        self.assertTrue(e['checks']['structured_results']['passed'])
        self.assertIsNone(e['checks']['source_support']['passed'])
        self.assertIsNone(e['task_success'])

    def test_verification_is_still_not_registration(self):
        def change(stages):
            edit(stages, lambda v: v['verification'].update(is_registration_action=True), 0)
        _, e, _ = self.run_case('GOV-TA-SA-007-ar', change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_pdf_layout_preserves_all_pages_and_critical_rules(self):
        package = ROOT / 'domains/government/scenarios/eg_property_portal_recovery_plan'
        spec = json.loads((package / 'source_manifest.json').read_text())['documents'][0]
        pages = extract(spec)
        self.assertEqual([p['page'] for p in pages], list(range(1, 32)))
        self.assertTrue(all(p['lines'] for p in pages))
        self.assertIn('2.5', '\n'.join(pages[18]['lines']))
        self.assertIn('ال تكرر عملية الدفع فورا', '\n'.join(pages[22]['lines']))
        self.assertIn('الرقم القومي للبائع أو المشتري', '\n'.join(pages[25]['lines']))
        self.assertIn('2.0', '\n'.join(pages[-1]['lines']))
        self.assertEqual(pages, json.loads((package / 'full_sources.json').read_text())['documents'][0]['pages'])


if __name__ == '__main__':
    unittest.main()
