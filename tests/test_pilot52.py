"""Cohort preservation and live-smoke evidence gates; no provider calls."""
from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from evaluation.check_functions import digest
from scripts import pilot52

ROOT = Path(__file__).resolve().parents[1]


class FollowupSelectionTests(unittest.TestCase):
    def test_exact_cohort_preserves_all_interrupted_and_government_failure_ids(self):
        rows = pilot52.cohort(ROOT)
        self.assertEqual(Counter(r["domain"] for r in rows), Counter(pilot52.COUNTS))
        ids = {r["task_id"] for r in rows}
        self.assertTrue(pilot52.INTERRUPTED | pilot52.GOVERNMENT_FAILURES <= ids)
        self.assertTrue({"COM-GI-028-ar", "COM-TA-002-ar"}.isdisjoint(ids))
        for domain in ("education", "healthcare"):
            self.assertEqual(sum(r["profile"] == "recovery" for r in rows if r["domain"] == domain), 5)

    def test_task_source_metadata_cannot_change_under_same_selection(self):
        selection = json.loads((ROOT / "configs/pilot52/selection.json").read_text())
        selection["tasks"][0]["source_commit"] = "different-source"
        original_load = pilot52.load_json
        def changed(path):
            return deepcopy(selection) if str(path).endswith("pilot52/selection.json") else original_load(path)
        with patch.object(pilot52, "load_json", side_effect=changed), self.assertRaisesRegex(ValueError, "source metadata"):
            pilot52.cohort(ROOT)

    def test_model_config_removes_unused_native_pack_and_records_new_policy(self):
        with patch.dict("os.environ", {}, clear=True):
            config, rows = pilot52.configuration(root=ROOT)
        self.assertEqual(len(rows), 52)
        self.assertNotIn("sarj-pilot-native-ar", config["packs"])
        self.assertEqual(config["user_simulator"]["mode"], "conversational")
        self.assertEqual(config["user_simulator"]["max_attempts"], 2)
        self.assertEqual(config["agent"]["model"], "openai/gpt-6.1-sol")
        self.assertEqual(config["agent"]["generation"]["max_tokens"], 16000)
        self.assertEqual(config["agent"]["user_reply_delivery"], "user_message")

    def test_explicit_filters_cannot_pull_in_optional_legacy_case(self):
        with self.assertRaisesRegex(ValueError, "outside the approved"):
            pilot52.configuration(root=ROOT, task_ids=["COM-TA-002-ar"])
        with self.assertRaisesRegex(ValueError, "filters conflict"):
            pilot52.configuration(root=ROOT, task_ids=["COM-GI-003-ar"], domains=["education"])
        config, rows = pilot52.configuration(root=ROOT, task_ids=["COM-GI-003-ar"])
        self.assertEqual(config["task_ids"], ["COM-GI-003-ar"])
        self.assertEqual(config["packs"], ["sarj-pilot-curation-ar"])

    def test_smoke_has_one_task_per_domain_and_cannot_mix_filters(self):
        config, rows = pilot52.configuration(root=ROOT, smoke=True)
        self.assertEqual(Counter(r["domain"] for r in rows), Counter({d: 1 for d in pilot52.COUNTS}))
        self.assertEqual(set(config["task_ids"]), pilot52.SMOKE_IDS)
        with self.assertRaisesRegex(ValueError, "do not combine"):
            pilot52.configuration(root=ROOT, smoke=True, domains=["commercial"])

    def test_control_is_scripted_and_never_instantiates_model_adapter(self):
        config, rows = pilot52.configuration(root=ROOT, engineering=True)
        self.assertEqual(config["agent"], {"type": "reference"})
        self.assertEqual(config["user_simulator"], {"mode": "scripted"})
        self.assertEqual(len(rows), 52)
        with patch("runtime.experiments.registry_for", side_effect=AssertionError("no load for list")), redirect_stdout(io.StringIO()) as out:
            self.assertEqual(pilot52.main(["list", "--json"]), 0)
        self.assertEqual(len(json.loads(out.getvalue())), 52)

    def test_run_requires_smoke_evidence_even_for_focused_tasks(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            pilot52.main(["run", "--output", "unused", "--task", "COM-GI-003-ar"])
        self.assertEqual(error.exception.code, 2)

    def test_notebook_is_clean_compiles_and_runs_new_tests_and_smoke_before_full_run(self):
        nb = json.loads((ROOT / "notebooks/pilot52.ipynb").read_text())
        cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
        for cell in cells:
            self.assertIsNone(cell["execution_count"])
            self.assertEqual(cell["outputs"], [])
            compile("".join(cell["source"]), "pilot52.ipynb", "exec")
        text = "\n".join("".join(c["source"]) for c in cells)
        self.assertIn("RUN_MODELS = False", text)
        self.assertIn("report['scope']", text)
        for module in pilot52.NEW_TEST_MODULES:
            self.assertIn(module, text)
        self.assertLess(text.index("'smoke', '--config'"), text.index("'run', '--config'"))
        self.assertIn("'--smoke-run', str(SMOKE_OUTPUT)", text)
        self.assertIn("manifest.get('selected_tasks') != 52", text)


class SmokeEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name)
        self.env = patch.dict("os.environ", {}, clear=True); self.env.start()
        self.config, self.rows = pilot52.configuration(root=ROOT, smoke=True)
        self.provenance = {"working_files_sha256": "source-v1", "inspect_ai_version": "pinned"}
        self.resolve = patch("runtime.experiments.resolve_config", side_effect=lambda c, root=ROOT: c); self.resolve.start()
        self.prov = patch("runtime.experiments.provenance", return_value=self.provenance); self.prov.start()
        experiment = {"config": self.config, "config_sha256": digest(self.config), "experiment_id": "fixture", "provenance": self.provenance}
        self.write(self.path / "experiment.json", experiment)
        attempts, spans = [], []
        for index, row in enumerate(self.rows, 1):
            tid, domain = row["task_id"], row["domain"]
            ref = f"{pilot52.pilot_pack_id(row)}/{tid}/trial-001/attempt-001"
            folder = self.path / ref
            trace, span = f"{index:032x}", f"{index:016x}"
            messages = [{"role": "user", "content": "initial"}, {"role": "user", "content": "reply"}]
            provider = {"capture_level": "inspect_provider_call", "provider_error": False, "response": {"id": "fixture-response"}}
            agent_call = {"request_messages": messages, "provider_receipt": provider}
            record = {"task_id": tid, "task_snapshot": {"domain": domain, "user_simulator": {"facts": {"patient_id": "patient-source-123"}}}, "termination": "final", "experiment_id": "fixture",
                      "config_sha256": digest(self.config), "telemetry": {"trace_id": trace, "span_id": span},
                      "agent": {"inference_calls": [agent_call]},
                      "user_simulator": {"mode": "conversational", "inference_calls": [{"call": 1, "status": "returned", "raw_response": "reply", "provider_receipt": provider}],
                                         "turns": [{"turn": 1, "status": "returned", "last_call": 1, "reply_sha256": digest("reply"), "question_sha256": digest("question")}]}}
            if domain in {"education", "healthcare"}:
                record["trace"] = [{"seq": 0, "type": "ask_user", "question": "question", "proposal": None, "reply": "reply", "delivered": True}]
                record["user_simulator"].update(user_tool_events=[], events=[{
                    "seq": 0, "question": "question", "proposal": None, "reply": "reply", "natural_reply": "reply",
                    "facts": [], "shared_facts": {}, "receipts": [], "user_tool_event_start": 0, "user_tool_event_end": 0,
                    "user_turn": 1, "receipt_version": "sarj-user-action-receipt-v1"}])
            else:
                record["curation_record"] = {"trace": [
                    {"seq": 0, "actor": "agent", "kind": "ask_user", "visibility": "agent", "payload": {"question": "question"}},
                    {"seq": 1, "actor": "user", "kind": "user_message", "visibility": "agent", "payload": {"source": "conversational", "in_reply_to": 0, "content": "reply"}}]}
            evaluation = {"task_id": tid, "status": "pending_review", "task_success": None}
            self.write(folder / "record.json", record); self.write(folder / "evaluation.json", evaluation)
            self.write(folder / "complete.json", {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)})
            self.write(folder / "inference/call-0001/request.json", {"messages": messages})
            self.write(folder / "inference/call-0001/result.json", agent_call)
            self.write(folder / "inference/call-0001/delivery.json", {"inference": agent_call, "synthetic": False})
            attempts.append({"task_id": tid, "path": ref, "trial": 1, "attempt": 1})
            spans.append({"name": "sarj.task", "context": {"trace_id": trace, "span_id": span}, "attributes": {"sarj.task.id": tid}})
        summary = {"attempts": attempts, "trials": 5, "planned_trials": 5, "infrastructure_attempts": 0, "unscored": 0}
        self.write(self.path / "summary.json", summary)
        self.write(self.path / "progress.json", {"attempts": attempts, "completed_trials": 5, "planned_trials": 5})
        self.write(self.path / "telemetry/fixture/status.json", {"closed": True, "status": "ok", "errors": [], "span_count": 5})
        (self.path / "telemetry/fixture/spans.jsonl").write_text("".join(json.dumps(s) + "\n" for s in spans))

    def tearDown(self):
        self.prov.stop(); self.resolve.stop(); self.env.stop(); self.temp.cleanup()

    @staticmethod
    def write(path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))

    def test_complete_smoke_checks_four_user_paths_without_claiming_semantic_pass(self):
        report = pilot52.audit_run(self.path, kind="smoke", root=ROOT)
        self.assertEqual(report["task_count"], 5)
        self.assertEqual(len(report["conversational_paths_exercised"]), 4)
        self.assertFalse(report["human_review_completed"])

    def test_smoke_with_different_model_cannot_gate_full_run(self):
        experiment = json.loads((self.path / "experiment.json").read_text())
        experiment["config"]["agent"]["model"] = "openai/different-model"
        self.write(self.path / "experiment.json", experiment)
        with self.assertRaisesRegex(ValueError, "different tasks, model"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_changed_source_requires_new_smoke(self):
        self.provenance["working_files_sha256"] = "source-v2"
        with self.assertRaisesRegex(ValueError, "different code"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_altered_record_is_rejected(self):
        record_path = next(self.path.glob("*/*/trial-*/attempt-*/record.json"))
        record = json.loads(record_path.read_text()); record["termination"] = "infrastructure_error"; self.write(record_path, record)
        with self.assertRaisesRegex(ValueError, "record/evaluation hash"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_old_tool_wrapped_reply_does_not_satisfy_user_delivery_gate(self):
        request = next(self.path.glob("*/*ES2*/trial-*/attempt-*/inference/call-*/request.json"))
        self.change_messages(request, [{"role": "user", "content": "initial"}, {"role": "tool", "content": '{"conversation":[{"role":"user","content":"reply"}]}'}])
        with self.assertRaisesRegex(ValueError, "top-level user message"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def change_messages(self, request, messages):
        self.write(request, {"messages": messages})
        record_path = request.parents[2] / "record.json"
        record = json.loads(record_path.read_text())
        result = record["agent"]["inference_calls"][0]
        result["request_messages"] = messages
        self.write(request.parent / "result.json", result)
        self.write(request.parent / "delivery.json", {"inference": result, "synthetic": False})
        self.update_record(record_path, record)

    def update_record(self, path, record):
        self.write(path, record)
        evaluation = json.loads((path.parent / "evaluation.json").read_text())
        self.write(path.parent / "complete.json", {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)})

    def test_unrelated_user_correction_does_not_satisfy_generated_reply_gate(self):
        request = next(self.path.glob("*/*ES2*/trial-*/attempt-*/inference/call-*/request.json"))
        self.change_messages(request, [{"role": "user", "content": "initial"}, {"role": "user", "content": "unrelated correction"}])
        with self.assertRaisesRegex(ValueError, "generated conversational"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def add_core_attachment(self):
        from integrations.pilot_data.conversational import fact_attachment
        request = next(self.path.glob("*/*HC1*/trial-*/attempt-*/inference/call-*/request.json"))
        path = request.parents[2] / "record.json"
        record = json.loads(path.read_text())
        user = record["user_simulator"]
        fact = record["task_snapshot"]["user_simulator"]["facts"]["patient_id"]
        result = {"ok": True, "topic": "patient_id", "fact": fact,
                  "delivery": "This fact will be attached to your completed user reply."}
        user["user_tool_events"] = [{"turn": 1, "status": "executed", "name": "share_fact", "arguments": {"topic": "patient_id"}, "result": result}]
        saved = user["events"][0]
        saved.update(facts=["patient_id"], shared_facts={"patient_id": fact}, user_tool_event_end=1,
                     receipts=[{"version": "sarj-user-action-receipt-v1", "name": "share_fact", "arguments": {"topic": "patient_id"},
                                "action_sha256": digest({"type": "ask_user", "question": "question"}), "trace_seq": 0,
                                "tool_event_index": 0, "ok": True, "topic": "patient_id", "fact": fact, "result_sha256": digest(result)}])
        saved["reply"] = "reply\n\n" + fact_attachment(saved["shared_facts"])
        record["trace"][0]["reply"] = saved["reply"]
        self.update_record(path, record)
        self.change_messages(request, [{"role": "user", "content": "initial"}, {"role": "user", "content": saved["reply"]}])
        return request, path

    def test_core_native_fact_attachment_matches_full_delivered_user_message(self):
        self.add_core_attachment()
        self.assertEqual(pilot52.audit_run(self.path, kind="smoke", root=ROOT)["status"], "passed")

    def test_core_appended_unreceipted_content_is_rejected_even_if_delivered(self):
        request, path = self.add_core_attachment()
        record = json.loads(path.read_text())
        saved = record["user_simulator"]["events"][0]
        saved["reply"] += "\nInvented additional fact."
        record["trace"][0]["reply"] = saved["reply"]
        self.update_record(path, record)
        self.change_messages(request, [{"role": "user", "content": "initial"}, {"role": "user", "content": saved["reply"]}])
        with self.assertRaisesRegex(ValueError, "attachment differs"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_core_fact_receipt_cannot_replace_source_value(self):
        request, path = self.add_core_attachment()
        record = json.loads(path.read_text())
        user = record["user_simulator"]
        tool = user["user_tool_events"][0]
        tool["result"]["fact"] = "invented-patient"
        user["events"][0]["receipts"][0].update(fact="invented-patient", result_sha256=digest(tool["result"]))
        self.update_record(path, record)
        with self.assertRaisesRegex(ValueError, "selected source fact"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_core_attachment_requires_actual_delivered_trace_event(self):
        request, path = self.add_core_attachment()
        record = json.loads(path.read_text())
        record["trace"][0]["delivered"] = False
        self.update_record(path, record)
        with self.assertRaisesRegex(ValueError, "delivered ask_user trace"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_mocked_user_receipt_cannot_gate_full_run(self):
        path = next(self.path.glob("*/*ES2*/trial-*/attempt-*/record.json"))
        record = json.loads(path.read_text())
        record["user_simulator"]["inference_calls"][0]["provider_receipt"] = None
        self.update_record(path, record)
        with self.assertRaisesRegex(ValueError, "user provider receipt"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_sdk_only_agent_receipt_cannot_gate_full_run(self):
        request = next(self.path.glob("*/*ES2*/trial-*/attempt-*/inference/call-*/request.json"))
        path = request.parents[2] / "record.json"
        record = json.loads(path.read_text())
        result = record["agent"]["inference_calls"][0]
        result["provider_receipt"]["capture_level"] = "inspect_sdk_input"
        self.write(request.parent / "result.json", result)
        self.write(request.parent / "delivery.json", {"inference": result, "synthetic": False})
        self.update_record(path, record)
        with self.assertRaisesRegex(ValueError, "completed provider receipt"):
            pilot52.audit_run(self.path, kind="smoke", root=ROOT)

    def test_trace_prefixes_join_without_changing_identity(self):
        path = self.path / "telemetry/fixture/spans.jsonl"
        spans = [json.loads(line) for line in path.read_text().splitlines()]
        for span in spans:
            span["context"] = {key: "0x" + value for key, value in span["context"].items()}
        path.write_text("".join(json.dumps(s) + "\n" for s in spans))
        self.assertEqual(pilot52.audit_run(self.path, kind="smoke", root=ROOT)["status"], "passed")

    def test_benchmark_failure_is_preserved_separately_from_infrastructure_gate(self):
        evaluation_path = next(self.path.glob("*/*/trial-*/attempt-*/evaluation.json"))
        evaluation = json.loads(evaluation_path.read_text()); evaluation.update(status="scored", task_success=False)
        self.write(evaluation_path, evaluation)
        record = json.loads((evaluation_path.parent / "record.json").read_text())
        self.write(evaluation_path.parent / "complete.json", {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)})
        report = pilot52.audit_run(self.path, kind="smoke", root=ROOT)
        self.assertEqual(report["status"], "passed")
        self.assertEqual(len(report["recorded_task_failures"]), 1)


if __name__ == "__main__":
    unittest.main()
