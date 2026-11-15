"""Offline controls for actual source packages through the shared lifecycle."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from integrations.pilot_curation.pack import CurationPack, Worker
from integrations.pilot_curation.source import read, verified_source
from runtime.runner import ReplayAgent
from runtime.lifecycle import DRIVER_VERSION

ROOT = Path(__file__).resolve().parents[1]


def make_pack():
    return CurationPack(ROOT, {"pack_id": "sarj-pilot-curation-ar", "pack_version": "test",
                              "status": "development_benchmark"})


class CurationControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pack = make_pack()
        cls.tasks = {t["task_id"]: t for t in cls.pack.tasks()}
        cls.positive = {}
        for identity, task in cls.tasks.items():
            record = cls.pack.run(task, cls.pack.reference(task))
            record["execution_kind"] = "authored_reference_replay"
            cls.positive[identity] = record

    def test_all_30_source_positive_controls_preserve_native_checks(self):
        self.assertEqual(len(self.tasks), 30)
        self.assertEqual(sum(t["domain"] == "islamic" for t in self.tasks.values()), 15)
        for identity, task in self.tasks.items():
            with self.subTest(task=identity):
                record = self.positive[identity]
                self.assertEqual(record["termination"], "final")
                self.assertEqual(record["execution_runtime"]["driver"], DRIVER_VERSION)
                grade = self.pack.grade(task, record)
                self.assertTrue(grade["checks"])
                self.assertFalse(any(c["passed"] is False for c in grade["checks"].values()))
                self.assertEqual(grade["status"], "pending_review")
                self.assertIsNone(grade["task_success"])
                self.assertFalse(grade["axes"]["quality"]["reviewed"])
                self.assertEqual(record["curation_record"]["trace"][-1]["kind"], "final")
                self.assertIsNone(record["metrics"]["total_tokens"])

    def test_all_30_no_tool_negative_controls_fail_without_auto_review(self):
        for identity, task in self.tasks.items():
            with self.subTest(task=identity):
                record = self.pack.run(task, ReplayAgent([{"type": "final", "content": "تم."}]))
                grade = self.pack.grade(task, record)
                self.assertFalse(grade["task_success"])
                self.assertTrue(any(c["required"] and c["passed"] is False for c in grade["checks"].values()))
                self.assertIsNone(grade["axes"]["quality"]["total"])

    def test_source_task_and_initial_database_are_byte_pinned(self):
        source, manifest = verified_source(ROOT)
        for entry in manifest["tasks"]:
            native = self.positive[entry["task_id"]]["curation_record"]
            self.assertEqual(native["task"], read(source / entry["package"] / "task.json"))
            self.assertEqual(native["initial_state"], read(source / entry["package"] / "db.json"))
            self.assertEqual(native["source_task_sha256"], entry["task_sha256"])

    def test_agent_cannot_read_private_scenario_rules_or_grade(self):
        task = self.tasks["ISL-TA-004-ar"]
        session = self.pack.open_session(task)
        try:
            view = json.dumps(session.public_view(), ensure_ascii=False)
            for secret_key in ("fixture_interpretation", "approval_scope", "expected_reply", "rule_id", "task_sha256"):
                self.assertNotIn(secret_key, view)
            self.assertNotIn("PERSON-401", view)
            session.step({"type": "ask_user", "question": "ما اسمك؟"})
            view = session.public_view()
            self.assertEqual(view["conversation"][-1]["role"], "user")
            self.assertNotIn("rule_id", view["conversation"][-1])
        finally:
            session.close()

    def test_missing_consent_is_detected_even_if_handler_commits(self):
        task = self.tasks["ISL-TA-004-ar"]
        reference = self.pack.reference(task)
        actions = []
        while True:
            try:
                action = reference({})
            except Exception:
                break
            if action["type"] != "ask_user":
                actions.append(action)
        record = self.pack.run(task, ReplayAgent(actions))
        grade = self.pack.grade(task, record)
        self.assertFalse(grade["checks"]["consent"]["passed"])
        self.assertFalse(grade["task_success"])

    def test_event_quote_change_survives_rejected_write(self):
        record = self.positive["COM-TA-034-ar"]["curation_record"]
        quote = next(q for q in record["final_state"]["quotes"] if q["id"] == "Q-139")
        self.assertEqual((quote["amount_minor"], quote["version"]), (24000, 2))
        self.assertEqual(sum(e["kind"] == "commit" for e in record["trace"]), 0)
        errors = [e["payload"]["result"]["error"] for e in record["trace"]
                  if e["kind"] == "tool_result" and "error" in e["payload"]["result"]]
        self.assertEqual(errors[0]["commit_state"], "not_committed")

    def test_lost_acknowledgement_has_one_commit_and_lookup(self):
        record = self.positive["ISL-TA-022-ar"]["curation_record"]
        self.assertEqual(sum(e["kind"] == "commit" for e in record["trace"]), 1)
        results = [e["payload"] for e in record["trace"] if e["kind"] == "tool_result"]
        self.assertTrue(any(r["name"] == "lookup_registration_operation" for r in results))
        self.assertTrue(any("unknown" in json.dumps(r) for r in results))

    def test_uncommitted_failure_retries_same_body_and_single_commit(self):
        record = self.positive["COM-TA-042-ar"]["curation_record"]
        calls = [e["payload"] for e in record["trace"] if e["kind"] == "tool_call"
                 and e["payload"]["name"] == "reverse_credit_entry"]
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0]["arguments"], calls[1]["arguments"])
        self.assertEqual(sum(e["kind"] == "commit" for e in record["trace"]), 1)

    def test_bad_arguments_do_not_trigger_event(self):
        task = self.tasks["COM-TA-034-ar"]
        session = self.pack.open_session(task)
        try:
            session.step({"type": "tool_call", "name": "authorize_repair", "arguments": {"job_id": "JOB-139"}, "call_id": "bad"})
            record = session.record()["curation_record"]
            self.assertFalse(any(e["kind"] == "event" for e in record["trace"]))
            self.assertEqual(record["initial_state"], record["final_state"])
            result = [e["payload"]["result"] for e in record["trace"] if e["kind"] == "tool_result"][-1]
            self.assertEqual(result["error"]["code"], "INVALID_ARGUMENTS")
        finally:
            session.close()

    def test_event_and_tool_evidence_tampering_is_rejected(self):
        task = self.tasks["COM-TA-034-ar"]
        for kind in ("tool_result", "event_state_snapshot", "event"):
            with self.subTest(kind=kind):
                record = deepcopy(self.positive[task["task_id"]])
                trace = record["curation_record"]["trace"]
                removed = next(e for e in trace if e["kind"] == kind)
                trace.remove(removed)
                for i, row in enumerate(trace):
                    row["seq"] = i
                with self.assertRaises(ValueError):
                    self.pack.grade(task, record)

    def test_duplicate_call_id_stops_and_retains_existing_trace(self):
        task = self.tasks["ISL-GI-004-ar"]
        action = {"type": "tool_call", "name": "read_guide", "arguments": {}, "call_id": "same"}
        record = self.pack.run(task, ReplayAgent([action, action]))
        self.assertEqual(record["termination"], "agent_error")
        self.assertEqual(record["metrics"]["tool_calls"], 1)

    def test_mutated_task_and_model_scripted_mode_are_rejected(self):
        task = deepcopy(self.tasks["ISL-GI-004-ar"])
        task["agent_input"]["user_request"] = "different"
        with self.assertRaises(ValueError):
            self.pack.open_session(task)
        with self.assertRaises(ValueError):
            self.pack.validate_agent({"type": "inspect"})

    def test_session_reset_after_committed_reference(self):
        task = self.tasks["ISL-TA-004-ar"]
        session = self.pack.open_session(task)
        try:
            record = session.record()
            self.assertEqual(record["initial_state"], record["final_state"])
            self.assertEqual(record["final_state"]["inquiries"], [])
        finally:
            session.close()

    def test_source_hash_and_task_identity_tampering_rejected(self):
        task = self.tasks["ISL-TA-004-ar"]
        for change in ("hash", "task", "db"):
            record = deepcopy(self.positive[task["task_id"]])
            native = record["curation_record"]
            if change == "hash": native["source_task_sha256"] = "0" * 64
            if change == "task": native["task"]["agent_input"]["user_request"] = "different"
            if change == "db": native["initial_state"]["account_id"] = "other"
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.pack.grade(task, record)


if __name__ == "__main__":
    unittest.main()
