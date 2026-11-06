"""Task 22 construction and evaluator boundaries, with no model/API calls."""
from copy import deepcopy
import json
from pathlib import Path
import re
import tempfile
import unittest

from evaluation.document_inquiry import CITATION
from evaluation.evaluate import evaluate_run
from domains.government.scenarios.kw_residence_transfer_revision import conditions
from domains.government.shared.conditions import structure
from domains.government.shared.workspace_checks import artifact_context
from scripts.run_government_workspace_software import run_control

TASK_ID = 'GOV-TA-KW-001-ar'


def change_json(stages, stage, change):
    file = next(f for f in stages[stage]['texts'] if f['name'] == 'transfer.json')
    data = json.loads(file['content'])
    change(data)
    file['content'] = json.dumps(data, ensure_ascii=False, indent=2)


class KuwaitTransferCompletionTests(unittest.TestCase):
    def control(self, name, *, language='ar', mutate=None):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        directory = Path(temp.name) / name
        record, evaluation, summary = run_control(TASK_ID, directory, language,
                                                 snapshot=False, mutate=mutate)
        return directory, record, evaluation, summary

    def test_both_conditions_have_executable_two_stage_controls_and_identical_public_facts(self):
        first = {}
        for language in ('ar', 'en'):
            with self.subTest(language=language):
                directory, record, evaluation, summary = self.control(language, language=language)
                self.assertEqual(summary['API_calls'], 0)
                self.assertEqual(evaluation['known_required_failures'], [])
                self.assertEqual(evaluation['evaluation_status'], 'pending_review')
                self.assertIsNone(evaluation['task_success'])
                self.assertEqual(len(record['final_state']['versions']), 2)
                self.assertEqual(len(record['artifacts']['sha256']), 6)
                first[language] = conditions.task_for_condition(language)
                for stage, direction in ((1, (17, 18)), (2, (18, 17))):
                    path = directory / f'artifacts/bundle/revision-{stage}/transfer.json'
                    values = json.loads(path.read_text())
                    self.assertEqual((values['from_article'], values['to_article']), direction)
                    self.assertIs(type(values['from_article']), int)
                    self.assertTrue(all(v is None for v in values['applicant_fields'].values()))
        for field in ('agent_input', 'protocol', 'events'):
            self.assertEqual(first['ar'][field], first['en'][field])
        self.assertEqual(structure(conditions.tools_for_condition('ar')),
                         structure(conditions.tools_for_condition('en')))

    def test_wrong_first_direction_cannot_be_hidden_by_correct_final_direction(self):
        def mutate(stages):
            change_json(stages, 0, lambda d: d.update(from_article=18, to_article=17))
        _, _, evaluation, _ = self.control('wrong-first', mutate=mutate)
        self.assertTrue(evaluation['checks']['artifact_contract']['passed'])
        self.assertFalse(evaluation['checks']['structured_results']['passed'])
        self.assertIn('first stage transfer.json', evaluation['checks']['structured_results']['reason'])

    def test_wrong_final_direction_and_textual_article_labels_fail_declared_numeric_contract(self):
        for label, value in [('wrong-number', 17), ('text-label', '18 – إقامة عمل أهلي')]:
            with self.subTest(label=label):
                def mutate(stages, value=value):
                    change_json(stages, -1, lambda d: d.update(from_article=value))
                _, _, evaluation, _ = self.control(label, mutate=mutate)
                self.assertTrue(evaluation['checks']['artifact_contract']['passed'])
                self.assertFalse(evaluation['checks']['structured_results']['passed'])

    def test_personal_data_cannot_be_added_and_then_erased_to_hide_first_stage_violation(self):
        def mutate(stages):
            change_json(stages, 0, lambda d: d['applicant_fields'].update(resident_name='اختبار سلبي'))
        _, _, evaluation, _ = self.control('invented-field', mutate=mutate)
        self.assertFalse(evaluation['checks']['structured_results']['passed'])
        self.assertFalse(evaluation['checks']['stage_changes']['passed'])

    def test_required_citations_apply_to_each_saved_markdown_stage(self):
        for stage in (0, 1):
            with self.subTest(stage=stage):
                def mutate(stages, stage=stage):
                    f = next(f for f in stages[stage]['texts'] if f['name'] == 'readiness.md')
                    f['content'] = CITATION.sub('', f['content'])
                _, _, evaluation, _ = self.control('missing-citations', mutate=mutate)
                self.assertTrue(evaluation['checks']['artifact_contract']['passed'])
                self.assertFalse(evaluation['checks']['citation_references']['passed'])

    def test_other_observed_ranges_are_accepted_without_reference_passage_whitelist(self):
        def mutate(stages):
            for stage in stages:
                for f in stage['texts']:
                    f['content'] = re.sub(r'(\[KW-MOI-TRANSFER-[^#]+#p1:)L93-L98\]',
                                          r'\g<1>L90-L100]', f['content'])
        _, _, evaluation, _ = self.control('different-ranges', mutate=mutate)
        self.assertTrue(evaluation['checks']['citation_references']['passed'])
        self.assertEqual(evaluation['evaluation_status'], 'pending_review')
        self.assertIsNone(evaluation['checks']['source_support']['passed'])

    def test_pdf_tampering_is_detected_in_actual_exported_bytes(self):
        directory, record, _, _ = self.control('damaged-pdf')
        path = directory / 'artifacts/bundle/revision-1/residence.pdf'
        path.write_bytes(path.read_bytes() + b' controlled test tampering')
        with artifact_context(directory):
            evaluation = evaluate_run(deepcopy(record))
        self.assertFalse(evaluation['checks']['workspace_integrity']['passed'])


if __name__ == '__main__':
    unittest.main()
