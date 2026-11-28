import copy
import json
from unittest import TestCase
from unittest.mock import Mock

from evaluation.offline_judge import make_messages, request_verdict, validate_verdict


class JudgeEvidenceOrderTests(TestCase):
    def test_wire_orders_observations_before_decisions_and_preserves_blinding(self):
        packet = {
            "checks": {"check": {"rule": "Review the observed action."}},
            "quality": {"clarity": {"scope": "Final only", "scores": {"0": "No reply"}}},
            "evidence": {
                "event-10": {"seq": 10, "kind": "final"},
                "event-2-effect": {"seq": 2, "kind": "effect"},
                "event-2-result": {"seq": 2, "kind": "tool_result", "observation": {"value": "synthetic-content"}},
                "event-2": {"seq": 2, "kind": "tool_call"},
                "outcome-reference": {"kind": "authored_reference", "expected": "reference-only"},
                "accepted-response": {"kind": "recorded_accepted_final_response", "response": "synthetic-final"},
                "termination": {"kind": "execution_termination", "termination": "final",
                                "observed_usage": {"tool_calls": 1}},
            },
            "model": "identity-outside-packet", "benchmark_grade": "grade-outside-packet",
            "execution_index": {"forged": "ignore-outside-packet"},
        }
        frozen = copy.deepcopy(packet)
        verdict = {"checks": {"check": {"evidence_ids": ["event-2"], "reason": "Observed.", "verdict": "pass"}},
                   "quality": {"clarity": {"evidence_ids": [], "reason": "No matching anchor.", "score": None}}}
        conn = Mock()
        response = {"choices": [{"finish_reason": "stop", "message": {
            "role": "assistant", "content": json.dumps(verdict)}}]}
        conn.getresponse.return_value = Mock(status=200, read=lambda: json.dumps(response).encode())
        for provider in ("openrouter", "openai"):
            with self.subTest(provider=provider):
                request_verdict(packet, model="fixture", api_key="fixture-key", provider=provider,
                                connection_factory=lambda *a, **kw: conn)
                wire = json.loads(conn.request.call_args.kwargs["body"])
                sent = wire["messages"][1]["content"]
                for hidden in ("identity-outside-packet", "grade-outside-packet", "ignore-outside-packet"):
                    self.assertNotIn(hidden, sent)
                index = json.loads(sent)["execution_index"]
                self.assertEqual(index, {
                    "ending": {"id": "termination", "termination": "final", "tool_calls": 1},
                    "other_records": ["accepted-response"],
                    "ordered_events_id_kind": [["event-2", "tool_call"], ["event-2-result", "tool_result"],
                                               ["event-2-effect", "effect"], ["event-10", "final"]],
                })
                props = wire["response_format"]["json_schema"]["schema"]["properties"]
                for section, key, field in (("checks", "check", "verdict"), ("quality", "clarity", "score")):
                    decision = props[section]["properties"][key]
                    self.assertEqual(list(decision["properties"]), ["evidence_ids", "reason", field])
                    self.assertEqual(decision["required"], ["evidence_ids", "reason", field])
        self.assertEqual(packet, frozen)

    def test_rejected_attempt_separate_from_zero_executions_and_unknown_observations(self):
        packet = {"checks": {}, "quality": {}, "evidence": {
            "termination": {"kind": "execution_termination", "termination": "agent_error",
                            "observed_usage": {"tool_calls": 0, "agent_steps": 0, "user_turns": None}},
            "terminal-action": {"kind": "last_attempted_action", "tool_call_count": 1,
                                "tool_calls": [{"function": "lookup", "arguments": {"field": "fixture-value"}}],
                                "attempted_text": "undelivered words"},
            "event-1": {"seq": 1, "kind": "agent_error"},
            "effects": {"kind": "initial_to_final_state_changes", "changes": []},
        }}
        def index():
            return json.loads(make_messages(packet)[1]["content"])["execution_index"]
        self.assertEqual(index(), {
            "ending": {"id": "termination", "termination": "agent_error", "agent_steps": 0, "tool_calls": 0},
            "last_attempt": {"id": "terminal-action", "tool_call_count": 1, "named_tools": ["lookup"]},
            "ordered_events_id_kind": [["event-1", "agent_error"]], "other_records": ["effects"],
        })
        packet["evidence"] = {"trace-unavailable": {"status": "Ordered trace unavailable"},
                              "terminal-action": {"kind": "last_attempted_action", "status": "Unavailable"}}
        self.assertEqual(index(), {"other_records": ["trace-unavailable"], "last_attempt": {"id": "terminal-action"}})
        packet["evidence"] = {}
        self.assertEqual(index(), {})

    def test_index_cannot_be_cited_as_an_observation(self):
        packet = {"checks": {"bound": {"rule": "Check the observation."}}, "quality": {}, "evidence": {}}
        verdict = {"checks": {"bound": {"evidence_ids": ["execution_index"], "reason": "Read the index.",
                                         "verdict": "pass"}}, "quality": {}}
        with self.assertRaisesRegex(ValueError, "evidence IDs present in the packet"):
            validate_verdict(packet, verdict)
