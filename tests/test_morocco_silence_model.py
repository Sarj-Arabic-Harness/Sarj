"""Task 8 API boundaries and frozen evidence, using mocked provider replies."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from domains.government.scenarios.ma_municipal_silence_certification import conditions
from scripts import grade_morocco_silence as grading
from scripts import run_government_model as runner
from tests.test_government_model import call, message, response


DOCUMENT = "MA-SRC-DECREE-2-22-141"


class MoroccoSilenceModelTests(unittest.TestCase):
    def execute(self, language, replies):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        requests = []

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            self.assertGreater(timeout, 0)
            self.assertLessEqual(timeout, 90)
            self.assertEqual(payload["max_output_tokens"], 8192)
            return replies[len(requests) - 1]

        directory, summary = runner.run(
            model="mock-task8-model", task_id=conditions.TASK_ID,
            tool_language=language, timeout_seconds=90, max_output_tokens=8192,
            output=Path(temporary.name) / "run", transport=transport)
        return directory, summary, requests

    def test_matched_interfaces_preserve_evidence_and_leave_semantics_unscored(self):
        first = {}
        answer = f"بداية الوثيقة [{DOCUMENT}#p1:L1-L2]"
        for language in ("ar", "en"):
            with self.subTest(language=language):
                directory, summary, requests = self.execute(language, [
                    response(call("read_document", json.dumps({
                        "document_id": DOCUMENT, "page": 1,
                        "start_line": 1, "max_lines": 2}), 1)),
                    response(message(answer))])
                first[language] = requests[0]
                record = json.loads((directory / "record.json").read_text())
                evaluated = json.loads((directory / "evaluation.pending.json").read_text())
                self.assertEqual(summary["termination"], "final")
                self.assertEqual(evaluated["evaluation_status"], "pending_review")
                self.assertIsNone(evaluated["task_success"])
                self.assertIsNone(evaluated["checks"]["answer_correctness"]["passed"])
                for check in ("observed_evidence_integrity", "citation_references", "unchanged_sources"):
                    self.assertTrue(evaluated["checks"][check]["passed"], check)
                manifest = grading.verify_run_inputs(record, directory / "manifest.json")
                for dependency in ("scripts/grade_morocco_silence.py",
                                   "scripts/run_morocco_silence_software.py"):
                    self.assertIn(dependency, manifest["sha256"])
                self.assertEqual(record["initial_state"], record["final_state"])
                self.assertEqual(record["final_answer"], answer)
                self.assertNotIn("artifacts", record)
                self.assertEqual(record["run_type"], "mocked_model_agent")
                template = json.loads((directory / "review.template.json").read_text())
                self.assertEqual(template["reviewer"], "")
                self.assertTrue(all(item["passed"] is None for item in template["checks"].values()))
                self.assertEqual({tool["name"] for tool in first[language]["tools"]},
                                 {"list_documents", "search_documents", "read_document"})
                self.assertFalse(first[language]["store"])
                self.assertFalse(first[language]["parallel_tool_calls"])
                self.assertIn("12000 حرفاً", first[language]["input"][0]["content"])
                serialized = json.dumps(first[language], ensure_ascii=False)
                for private in ("reference_answer", "source_map", "answer_correctness", "M1", "#p2:L"):
                    self.assertNotIn(private, serialized)
        self.assertEqual({k: v for k, v in first["ar"].items() if k != "tools"},
                         {k: v for k, v in first["en"].items() if k != "tools"})
        self.assertNotEqual(first["ar"]["tools"], first["en"]["tools"])

    def test_unoffered_capability_is_rejected_without_government_or_workspace_changes(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                directory, summary, requests = self.execute(language, [
                    response(call("submit_municipal_application", "{}", 1)),
                    response(message("لم يُقدّم أي طلب رسمي."))])
                result = json.loads(requests[1]["input"][-1]["output"])
                self.assertEqual(result, {"error": {
                    "code": "UNKNOWN_TOOL",
                    "message": conditions.error_messages_for(language)["UNKNOWN_TOOL"],
                    "commit_state": "not_committed"}})
                record = json.loads((directory / "record.json").read_text())
                self.assertEqual(record["initial_state"], record["final_state"])
                self.assertEqual(summary["termination"], "final")
                self.assertIsNone(summary["task_success"])


if __name__ == "__main__":
    unittest.main()
