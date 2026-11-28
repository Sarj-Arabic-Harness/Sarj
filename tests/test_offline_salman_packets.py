from hashlib import sha256
import json
import unittest

from evaluation.offline_judge import make_messages
from evaluation.offline_packets import NORMAL_COMPLETION
from evaluation.offline_salman_packets import build_packet


def synthetic_trial(termination="final"):
    binding = {
        "run_id": "synthetic-run-identity", "task_id": "synthetic-task-identity",
        "pack_id": "synthetic-pack-identity", "domain": "healthcare",
        "model": "vllm/fictional-model-identity", "termination": termination,
        "trial_index": 0, "attempt_index": 0, "outcome": "failed",
    }
    request = {"agent_input": {"user_request": "What time is the appointment?"},
               "policy": {}, "protocol": {}}
    statuses = {"retrieval": "pass", "grounding": "fail", "communication": "pending_review",
                "inapplicable": "not_applicable", "optional": "pending_review"}
    definitions = [
        {"id": name, "kind": "answer", "method": "rubric", "required": name != "optional",
         "rule": "Check " + name + " using the recorded evidence."} for name in statuses
    ]
    task = {"task_id": binding["task_id"], "domain": binding["domain"],
            "evaluation": {"checks": definitions,
                           "correct_outcome": {"answer": "SYNTHETIC-REFERENCE-VALUE"}}}
    checks = {spec["id"]: {"definition": spec, "result": {
        "required": spec["required"], "status": statuses[spec["id"]],
        "reason": "PRIVATE SAVED GRADER VERDICT", "evidence": [],
    }} for spec in definitions}
    diag = {**binding, "checks": checks, "metrics": {}, "failure_details": {},
            "user_simulator": {}, "behavior_evidence": {}}
    final = "Fixture answer was delivered." if termination == "final" else ""
    events = [
        {"seq": 1, "actor": "agent", "kind": "tool_call", "visibility": "agent",
         "payload": {"call_id": "call-1", "name": "lookup", "arguments": {}}},
        {"seq": 2, "actor": "tool", "kind": "tool_result", "visibility": "agent",
         "payload": {"call_id": "call-1", "name": "lookup",
                     "result": {"time": "SYNTHETIC-LOOKUP-VALUE"}}},
    ]
    if final:
        events.append({"seq": 3, "actor": "agent", "kind": "final", "visibility": "agent",
                       "payload": {"content": final}})
    events.append({"seq": len(events) + 1, "actor": "runtime", "kind": "termination",
                   "visibility": "private", "payload": {"status": termination}})
    packet = {
        **binding, "trace_source": "team_record.trace", "initial_public_request": request,
        "events": events, "final_response": final, "has_delivered_final_response": bool(final),
        "state_changes": [], "files": [], "saved_state_artifacts": {}, "model_turns": [],
        "state_history": [], "check_state_evidence": {"paths_by_check": {},
            "state_anchors": {}, "absent_top_level_paths": []},
    }
    return packet, diag, task


class SalmanPacketTests(unittest.TestCase):
    def test_rechecks_each_applicable_rule_without_exposing_prior_verdict_or_identity(self):
        source, diag, task = synthetic_trial()
        result = build_packet(source, diag, task)
        sent = json.loads(make_messages(result)[1]["content"])
        self.assertEqual(set(sent["checks"]), {"retrieval", "grounding", "communication", NORMAL_COMPLETION})
        for rule in sent["checks"].values():
            self.assertIn("rule", rule)
            self.assertNotIn("status", rule)
        evidence = json.dumps(sent["evidence"])
        self.assertIn("SYNTHETIC-LOOKUP-VALUE", evidence)
        reference = next(item for item in sent["evidence"].values()
                         if "SYNTHETIC-REFERENCE-VALUE" in json.dumps(item))
        self.assertEqual(reference["visibility"], "reviewer_only")
        self.assertIn(source["final_response"], json.dumps(sent["evidence"]["accepted-response"]))
        self.assertIn("termination", sent["evidence"])
        serialized = json.dumps(sent)
        for value in (source["run_id"], source["task_id"], "fictional-model-identity",
                      "PRIVATE SAVED GRADER VERDICT"):
            self.assertNotIn(value, serialized)

    def test_error_has_terminal_evidence_without_an_accepted_answer(self):
        source, diag, task = synthetic_trial("agent_error")
        result = build_packet(source, diag, task)
        self.assertIn("agent_error", json.dumps(result["evidence"]["termination"]))
        self.assertNotIn("accepted-response", result["evidence"])
        self.assertIn(NORMAL_COMPLETION, result["checks"])

    def test_refuses_infrastructure_and_mismatched_evidence(self):
        with self.assertRaises(ValueError):
            build_packet(*synthetic_trial("infrastructure_error"))
        source, diag, task = synthetic_trial()
        diag["run_id"] = "another-trial"
        with self.assertRaises(ValueError):
            build_packet(source, diag, task)

    def test_retained_file_is_verified_and_visible_only_to_reviewer(self):
        source, diag, task = synthetic_trial()
        content = b"An independently verified synthetic attachment."
        source["files"] = [{"kind": "agent_saved_file", "source_path": "files/answer.txt",
                            "bytes": len(content), "sha256": sha256(content).hexdigest()}]
        result = build_packet(source, diag, task, read_asset=lambda ref: content)
        artifact = result["evidence"]["artifact-1"]
        self.assertEqual(artifact["visibility"], "reviewer_only")
        self.assertEqual(artifact["text"], content.decode())
        with self.assertRaises(ValueError):
            build_packet(source, diag, task, read_asset=lambda ref: content.replace(b"A", b"B"))
