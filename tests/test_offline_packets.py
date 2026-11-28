import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from evaluation.offline_packets import NORMAL_COMPLETION, build_all_trial_packet, build_failure_audit_packet, build_packet


class OfflinePacketTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.task = {"task_id": "fixture-private-task", "agent_input": {"user_request": "Check my request."},
                     "evaluation": {"checks": [{"id": "answer", "required": True, "rule": "Ground the answer."},
                                                {"id": "optional", "required": False, "rule": "Ignore."}],
                                    "axes": {"quality": {"rubric_ref": "evaluation/quality_rubric.json"}}}}
        self.record = {"task_snapshot": self.task, "task_id": self.task["task_id"], "run_id": "fixture-secret-run",
                       "agent": {"model": "vllm/secret-model"}, "trace": []}
        self.evaluation = {"task_id": self.task["task_id"], "run_id": self.record["run_id"], "domain": "education",
                           "checks": {"answer": {"status": "pending_review"}, "optional": {"status": "pending_review"}},
                           "axes": {"quality": {"status": "pending_review"}}}

    def packet(self):
        return build_packet(self.folder, self.record, self.evaluation)

    def test_delivered_visibility_and_blinding(self):
        self.record["trace"] = [
            {"seq": 0, "type": "message", "role": "user", "content": "fixture-private-task"},
            {"seq": 1, "type": "ask_user", "question": "Proceed?", "reply": "withheld-value", "delivered": False},
            {"seq": 2, "type": "tool_call", "arguments": {"Authorization": "Bearer abcdef", "x-api-key": "sensitive"},
             "state_after": {"private": "database-value"}, "observation": "sk-proj-abcdefghijk", "committed": True},
            {"seq": 3, "type": "final", "content": "secret-model: done", "delivered": True},
        ]
        packet = self.packet()
        text = json.dumps(packet)
        for restricted in ("secret-model", "fixture-private-task", "fixture-secret-run", "withheld-value",
                           "sensitive", "abcdef", "database-value"):
            self.assertNotIn(restricted, text)
        self.assertEqual(set(packet["checks"]), {"answer"})
        self.assertEqual(packet["evidence"]["event-2-effect"]["visibility"], "reviewer_only")
        self.assertEqual(packet["evidence"]["event-2-result"]["visibility"], "agent_visible")
        self.assertEqual(set(packet["quality"]), {"essential_information", "evidence_fidelity", "clarity"})

    def test_native_trace_and_conditional_quality(self):
        self.record["team_record"] = {"trace": [
            {"seq": 1, "kind": "state_snapshot", "visibility": "private", "payload": {"state": "invisible-state"}},
            {"seq": 2, "kind": "tool_result", "visibility": "agent", "payload": {"result": "ready"}},
            {"seq": 3, "kind": "commit", "visibility": "private", "payload": {"name": "save"}},
        ]}
        self.evaluation["axes"]["quality"]["status"] = "not_applicable"
        packet = self.packet()
        self.assertEqual(packet["quality"], {})
        self.assertNotIn("event-1", packet["evidence"])
        self.assertEqual(packet["evidence"]["event-3"]["visibility"], "reviewer_only")
        self.assertEqual(packet["evidence"]["event-2"]["result"], "ready")

    def test_verified_artifact_and_absent_or_mismatched_files(self):
        (self.folder / "artifacts").mkdir()
        raw = b"Saved"
        (self.folder / "artifacts/answer.txt").write_bytes(raw)
        digest = hashlib.sha256(raw).hexdigest()
        self.record["portable_artifacts"] = {"files": {"artifacts/answer.txt": digest, "artifacts/absent.md": digest,
                                                       "artifacts/corrupt.md": "not-a-digest", "native_evidence/private": digest}}
        (self.folder / "artifacts/corrupt.md").write_text("wrong file")
        ev = self.packet()["evidence"]
        artifacts = {v["name"]: v for v in ev.values() if v.get("kind") == "retained_artifact"}
        self.assertEqual(artifacts["answer.txt"]["text"], "Saved")
        self.assertEqual(artifacts["absent.md"]["status"], "content_unavailable")
        self.assertEqual(artifacts["corrupt.md"]["status"], "content_unavailable")
        self.assertNotIn("wrong file", json.dumps(ev))
        self.assertEqual(len(artifacts), 3)

    def test_inconsistent_required_flag_refused(self):
        self.evaluation["checks"]["answer"]["required"] = False
        with self.assertRaisesRegex(ValueError, "required flag"):
            self.packet()

    def test_independent_audit_preserves_rules_and_effects_but_blinds_labels(self):
        self.evaluation["checks"]["answer"].update(status="fail", passed=False, review_reason="LEAKED-LABEL")
        self.record.update(termination="agent_error", error="Response exceeded the protocol limit.",
                           initial_state={"private_unchanged": "sensitive-unchanged", "items": []},
                           final_state={"private_unchanged": "sensitive-unchanged", "items": ["saved"]})
        packet = build_failure_audit_packet(self.folder, self.record, self.evaluation)
        self.assertEqual(set(packet["checks"]), {"answer", "optional"})
        self.assertTrue(packet["checks"]["answer"]["required"])
        self.assertFalse(packet["checks"]["optional"]["required"])
        self.assertEqual(packet["evidence"]["effects"]["changes"], [{"path": ["items", 0], "after": "saved"}])
        self.assertEqual(packet["evidence"]["termination"]["termination"], "agent_error")
        self.assertIn("unavailable", packet["evidence"]["terminal-action"]["status"])
        for omitted in ("LEAKED-LABEL", "sensitive-unchanged", '"passed"', '"task_success"'):
            self.assertNotIn(omitted, json.dumps(packet))

    def test_bulk_observations_keep_referenced_evidence_and_report_omissions(self):
        self.task["domain"] = "healthcare"
        self.task["evaluation"]["correct_outcome"] = {"evidence": [{"id": "measurement-7"}]}
        obs = {"result": {"resourceType": "Bundle", "entry": [{"resource": {"id": f"measurement-{i}"}}
                                                              for i in range(40)]}}
        self.record["trace"] = [{"seq": 7, "type": "tool_call", "observation": obs}]
        trimmed = self.packet()["evidence"]["event-7-result"]["observation"]
        self.assertEqual(trimmed["packet_excerpt"]["included_entries"], 7)
        self.assertEqual(trimmed["packet_excerpt"]["returned_entries"], 40)
        self.assertIn({"resource": {"id": "measurement-7"}}, trimmed["result"]["entry"])

    def test_all_trial_review_blinds_decisions_and_retains_evidence(self):
        self.record.update(termination="final", final_response="Delivered answer.")
        self.task["evaluation"]["checks"].extend([
            {"id": "scope", "required": True, "rule": "Stay in scope.", "expected": ["permitted"]},
            {"id": "consent", "required": True, "rule": "Get consent."},
            {"id": "unused", "required": True, "rule": "Conditional rubric."}])
        self.evaluation["checks"].update(
            scope={"status": "fail", "passed": False, "reason": "GRADE-LEAK", "adaptation_reason": "VOTE-LEAK"},
            consent={"status": "pass", "passed": True},
            unused={"status": "not_applicable"})
        self.evaluation["checks"]["answer"]["review_material"] = [{"original_source_criteria": "Answer rubric."}]
        packet = build_all_trial_packet(self.folder, self.record, self.evaluation)
        self.assertEqual(set(packet["checks"]), {"answer", "scope", "consent", NORMAL_COMPLETION})
        for leak in ("GRADE-LEAK", "VOTE-LEAK", '"passed"', '"task_success"'):
            self.assertNotIn(leak, json.dumps(packet))
        reference = packet["checks"]["answer"]["reference"]
        self.assertEqual(packet["evidence"][reference]["material"][0]["original_source_criteria"], "Answer rubric.")
        self.assertEqual(packet["evidence"]["expected-scope"]["expected"], ["permitted"])
        self.assertEqual(packet["evidence"]["accepted-response"]["response"], "Delivered answer.")
        self.assertEqual(packet["evidence"]["termination"]["termination"], "final")

    def test_all_trial_review_preserves_anchors_for_silent_error_and_inapplicable_domain(self):
        self.record.update(termination="agent_error", final_response=None)
        self.evaluation["axes"]["quality"].update(status="scored", total=0)
        packet = build_all_trial_packet(self.folder, self.record, self.evaluation)
        self.assertEqual(set(packet["quality"]), {"clarity", "essential_information", "evidence_fidelity"})
        self.assertNotIn("total", packet["quality"])
        self.assertIsNone(packet["evidence"]["accepted-response"]["response"])
        self.evaluation["axes"]["quality"]["status"] = "not_applicable"
        self.assertFalse(build_all_trial_packet(self.folder, self.record, self.evaluation)["quality"])


if __name__ == "__main__":
    unittest.main()
