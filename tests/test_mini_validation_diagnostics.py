from unittest import TestCase
from unittest.mock import patch

from scripts import judge_mini_with_fallback as runner
from tests import test_mini_judge_fallback as fixtures


class MiniValidationDiagnosticsTests(TestCase):
    setUp = fixtures.MiniJudgeFallbackTests.setUp
    make_trial = fixtures.MiniJudgeFallbackTests.make_trial
    invoke = fixtures.MiniJudgeFallbackTests.invoke
    run_worker = fixtures.MiniJudgeFallbackTests.run_worker

    def test_first_and_second_errors_get_separate_safe_categories(self):
        errors = [ValueError("Unexpected or missing fields in private-check-name"),
                  ValueError("Expected a list of evidence IDs present in the packet")]
        with patch.object(runner, "request_one", side_effect=errors) as request:
            message = self.run_worker("--execute", "--limit", "1", expected_exit=1)
        self.assertEqual(request.call_count, 2)
        self.assertIn("invalid verdict (missing or unexpected verdict fields)", message)
        self.assertIn("Second verdict failed validation (malformed or unknown evidence IDs)", message)
        self.assertNotIn("private-check-name", message)

    def test_unknown_value_error_remains_private_and_is_not_retried(self):
        with patch.object(runner, "request_one", side_effect=ValueError("private-response")) as request:
            message = self.run_worker("--execute", "--limit", "1", expected_exit=1)
        self.assertEqual(request.call_count, 1)
        self.assertNotIn("private-response", message)

    def test_ambiguous_citation_error_does_not_claim_an_exact_cause(self):
        issue = runner.InvalidJudgeVerdict.from_validation_error(
            ValueError("Non-abstaining decisions require evidence; citations must be unique"))
        self.assertEqual(str(issue), "repeated citations or an uncited decision")
