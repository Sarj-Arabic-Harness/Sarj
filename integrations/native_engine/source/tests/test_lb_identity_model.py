"""Mocked Task 4 API exchange tests with actual local files, never live inference."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from evaluation.evaluate import digest_record
from domains.government.scenarios.lb_identity_replacement import conditions, tools
from domains.government.scenarios.lb_civil_extract_inquiry import tools as old_tools
from domains.government.scenarios.lb_civil_extract_inquiry.conditions import load_condition_trial as old_trial
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import EvidenceError, export
from tests.test_government_model import call, message, response


MECHANISM = "LB-SRC-DGCS-ID-MECHANISM"
FORM = "LB-SRC-DGCS-IDENTIFICATION-FORM"
FILE_ID = "LB-FILE-DGCS-IDENTIFICATION"


class LBIdentityModelTests(unittest.TestCase):
    def execute(self, language="ar", *, trial=None, transport_override=None):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        requests = []
        checklist = (tools.PACKAGE / "reference_answer.md").read_text(encoding="utf-8")

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            self.assertGreater(timeout, 0)
            self.assertLessEqual(timeout, 45)
            n = len(requests)
            if transport_override is not None:
                return transport_override(payload, n)
            if n == 1:
                return response(call("read_document", json.dumps({"document_id": MECHANISM, "max_lines": 120}), n))
            if n == 2:
                return response(call("read_document", json.dumps({"document_id": FORM, "max_lines": 120}), n))
            if n == 3:
                return response(call("import_source_file", json.dumps({"file_id": FILE_ID}), n))
            result = json.loads(payload["input"][-1]["output"])
            if n == 4:
                return response(call("save_packet", json.dumps({
                    "checklist_text": checklist, "attachment_ids": [result["artifact"]["id"]]},
                    ensure_ascii=False), n))
            return response(message("حُفظت الحزمة المحلية في " + result["checklist_path"]))

        directory, summary = runner.run(model="mock-requested-model", task_id=conditions.TASK_ID,
            tool_language=language, output=Path(temporary.name) / "episode", transport=transport,
            trial=trial)
        record = json.loads((directory / "record.json").read_text(encoding="utf-8"))
        return directory, summary, record, requests

    def test_actual_packet_bytes_are_exported_before_evaluation_and_digest_binding(self):
        original = runner.evaluate_run
        checked = []

        def inspect(record):
            # The record itself stays portable; exported-file checks run inside
            # the API wrapper's filesystem context and must pass before grading.
            self.assertEqual(record["artifacts"]["root"], "artifacts")
            self.assertTrue(record["artifacts"]["sha256"])
            checked.append(True)
            return original(record)

        with patch.object(runner, "evaluate_run", side_effect=inspect):
            directory, summary, record, requests = self.execute()
        self.assertEqual(checked, [True])
        self.assertEqual(summary["termination"], "final")
        self.assertEqual(summary["model_requests"], 5)
        self.assertEqual(summary["tool_calls"], 4)
        self.assertEqual(summary["evaluation_status"], "pending_review")
        self.assertIsNone(summary["task_success"])
        manifest = record["artifacts"]
        files = {path.relative_to(directory / "artifacts").as_posix()
                 for path in (directory / "artifacts").rglob("*") if path.is_file()}
        self.assertEqual(files, set(manifest["sha256"]))
        for name in files:
            data = (directory / "artifacts" / name).read_bytes()
            self.assertEqual(manifest["bytes"][name], len(data))
            self.assertEqual(manifest["sha256"][name], hashlib.sha256(data).hexdigest())
        imported = json.loads(requests[3]["input"][-1]["output"])["artifact"]
        saved = json.loads(requests[4]["input"][-1]["output"])
        self.assertEqual((directory / "artifacts" / imported["relative_path"]).read_bytes(),
                         (tools.PACKAGE / "evidence/dgcs_identification_affidavit.pdf").read_bytes())
        self.assertTrue((directory / "artifacts" / saved["checklist_path"]).is_file())
        evaluation = json.loads((directory / "evaluation.pending.json").read_text())
        for check_id, value in evaluation["checks"].items():
            if value["method"] == "deterministic":
                self.assertTrue(value["passed"], (check_id, evaluation))
            else:
                self.assertIsNone(value["passed"])
        template = json.loads((directory / "review.template.json").read_text())
        self.assertEqual(template["run_digest"], digest_record(record))
        self.assertEqual(template["reviewer"], "")
        snapshot = json.loads((directory / "manifest.json").read_text())["sha256"]
        self.assertIn("scripts/grade_identity_replacement.py", snapshot)
        self.assertIn("domains/government/scenarios/lb_identity_replacement/workspace.py", snapshot)
        self.assertIn("runtime/runner.py", snapshot)

    def test_matched_conditions_keep_task_sources_identifiers_and_behavior_fixed(self):
        requests = {}
        for language in ("ar", "en"):
            _, _, record, requests[language] = self.execute(language)
            first = requests[language][0]
            self.assertEqual(len(first["input"]), 2)
            self.assertEqual(first["input"][1]["content"], record["task"]["agent_input"]["user_request"])
            self.assertEqual(first["instructions"], (tools.PACKAGE / "policy.md").read_text())
            self.assertFalse(first["store"])
            self.assertFalse(first["parallel_tool_calls"])
            self.assertEqual({t["name"] for t in first["tools"]}, tools.TOOL_NAMES)
            serialized = json.dumps(first, ensure_ascii=False)
            for private in ("private_reference", "reference_answer.md", "packet_correctness",
                            "source_notes", "LB-FILE-DGCS-IDENTIFICATION", "الستة أشهر"):
                self.assertNotIn(private, serialized)
            for later in requests[language][1:]:
                self.assertNotIn('"locator"', json.dumps(later, ensure_ascii=False))
                self.assertNotIn('"private_construction_notes"', json.dumps(later, ensure_ascii=False))
        for ar, en in zip(requests["ar"], requests["en"]):
            self.assertEqual({k: v for k, v in ar.items() if k != "tools"},
                             {k: v for k, v in en.items() if k != "tools"})
            self.assertNotEqual(ar["tools"], en["tools"])

    def test_unregistered_tool_is_not_executed_and_errors_are_localized(self):
        for language in ("ar", "en"):
            def replies(payload, number):
                if number == 1:
                    return response(call("browser_search", '{"query":"outside sources"}', number))
                actual = json.loads(payload["input"][-1]["output"])
                self.assertEqual(actual["error"]["code"], "UNKNOWN_TOOL")
                self.assertEqual(actual["error"]["message"], conditions.error_messages_for(language)["UNKNOWN_TOOL"])
                return response(message("لم تُنشأ حزمة بعد."))
            _, summary, record, _ = self.execute(language, transport_override=replies)
            self.assertEqual(record["initial_state"], record["final_state"])
            self.assertEqual(record["artifacts"]["sha256"], {})
            self.assertIsNone(summary["task_success"])

    def test_export_failure_is_preserved_as_infrastructure_not_reconstructed_success(self):
        trial = conditions.load_condition_trial("ar")
        with patch.object(trial.handler, "export_artifacts", side_effect=FileNotFoundError("lost workspace file")):
            directory, summary, record, _ = self.execute(trial=trial)
        self.assertEqual(summary["termination"], "infrastructure_error")
        self.assertEqual(summary["evaluation_status"], "infrastructure_error")
        self.assertIsNone(summary["task_success"])
        self.assertNotIn("artifacts", record)
        self.assertFalse((directory / "artifacts").exists())
        self.assertTrue(any(e["kind"] == "infrastructure_error" and
                            e["payload"].get("component") == "artifact_export" for e in record["trace"]))
        self.assertTrue((directory / "record.json").is_file())
        self.assertTrue((directory / "api_calls/005.response.json").is_file())

    def test_factory_is_per_trial_and_previous_task_keeps_its_execute_handler(self):
        first = conditions.load_condition_trial("ar")
        second = conditions.load_condition_trial("ar")
        self.addCleanup(first.handler.close)
        self.addCleanup(second.handler.close)
        self.assertIsNot(first.handler, second.handler)
        first.call("import_source_file", file_id=FILE_ID)
        self.assertEqual(second.state, second.initial_state)
        self.assertEqual(second.call("read_packet"), {"revision": 0, "packet": None})
        self.assertIs(old_trial("ar").handler, old_tools.execute)

    def test_walkthrough_links_exported_files_and_rejects_changed_artifact(self):
        directory, _, record, requests = self.execute()
        rendered = export(directory).read_text(encoding="utf-8")
        for name in record["artifacts"]["sha256"]:
            self.assertIn("artifacts/" + name, rendered)
        self.assertIn("Actual saved workspace artifacts", rendered)
        saved = json.loads(requests[4]["input"][-1]["output"])
        (directory / "artifacts" / saved["checklist_path"]).write_text("modified output")
        with self.assertRaisesRegex(EvidenceError, "artifact bytes"):
            export(directory)


if __name__ == "__main__":
    unittest.main()
