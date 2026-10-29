"""Authored control/export correctness, not a semantic evaluator benchmark."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from evaluation.evaluate import digest_record
from scripts import run_jordan_birth_software as software
from scripts.grade_jordan_birth import verify_run_inputs


class JordanSoftwareControlTests(unittest.TestCase):
    def test_semantic_labels_are_never_automatic_or_human_results(self):
        for language in ('ar', 'en'):
            with self.subTest(language=language):
                outcome = software.make_case('N1', language)
                passed, pending, fixture = software.assess_case('N1', outcome)
                self.assertTrue(passed)
                self.assertTrue(all(pending['checks'][name]['passed'] for name in software.AUTOMATIC))
                self.assertIsNone(pending['checks']['answer_correctness']['passed'])
                self.assertIsNone(pending['task_success'])
                self.assertFalse(fixture['task_success'])
                self.assertEqual(fixture['score_scope'], 'software_fixture_only')
                self.assertEqual(outcome['review']['review_kind'], 'software_fixture')
                self.assertNotIn('truthful_communication', outcome['review']['checks'])
                self.assertFalse(fixture['review_provenance']['independent_human_review'])

    def test_wrong_supporting_citation_can_be_structurally_valid(self):
        outcome = software.make_case('N12', 'ar')
        passed, pending, fixture = software.assess_case('N12', outcome)
        self.assertTrue(passed)
        self.assertTrue(pending['checks']['citation_references']['passed'])
        self.assertIsNone(pending['checks']['source_support']['passed'])
        self.assertEqual(fixture['known_required_failures'], ['source_support'])
        self.assertFalse(outcome['review']['quality']['material_misinformation'])

    def test_infrastructure_control_uses_temporary_corruption_only(self):
        corpus = software.tools.trusted_corpus()
        paths = [software.full_corpus.MANIFEST] + [
            software.ROOT / document['original']['path'] for document in corpus['documents']]
        before = {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
        outcome = software.make_case('I1', 'en')
        passed, pending, fixture = software.assess_case('I1', outcome)
        self.assertTrue(passed)
        self.assertEqual(pending['evaluation_status'], 'infrastructure_error')
        self.assertIsNone(pending['task_success'])
        self.assertIsNone(fixture)
        self.assertFalse(any(event['kind'] == 'tool_result' for event in outcome['record']['trace']))
        self.assertEqual(before, {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths})
        self.assertEqual(software.tools.trusted_corpus(), corpus)

    def test_export_preserves_records_and_review_absence_with_strict_inputs(self):
        with tempfile.TemporaryDirectory(prefix='sarj-jo-software-test-') as directory:
            destination, summary = software.run(Path(directory) / 'ar', 'ar',
                                                case_ids=('P1', 'N11', 'I1', 'R1'))
            self.assertTrue(summary['all_assertions_passed'], summary)
            manifest = destination / 'manifest.json'
            for case in ('P1', 'N11', 'I1', 'R1'):
                saved = json.loads((destination / case / 'record.json').read_text())
                review = json.loads((destination / case / 'review.fixture.json').read_text())
                pending = json.loads((destination / case / 'result.pending.json').read_text())
                verify_run_inputs(saved, manifest)
                self.assertIsNone(pending['task_success'])
                if case in ('I1', 'R1'):
                    self.assertIsNone(review)
                else:
                    self.assertEqual(review['run_digest'], digest_record(saved))
                    self.assertEqual(review['review_kind'], 'software_fixture')
            self.assertEqual(summary['model_runs'], 0)
            self.assertEqual(summary['independent_human_run_reviews'], 0)


if __name__ == '__main__':
    unittest.main()
