from copy import deepcopy
import unittest

from evaluation import offline_communication_absence as audit


def packet():
    return {
        "purpose": "all_trials_independent_review",
        "quality": {k: deepcopy(v[0]) for k, v in audit.native_absence_criteria().items()},
        "evidence": {
            "termination": {"kind": "execution_termination", "termination": "agent_error",
                            "observed_usage": {"agent_steps": 0, "tool_calls": 0, "user_turns": 0}},
            "terminal-action": {"kind": "last_attempted_action", "tool_call_count": 1,
                                "tool_calls": [{"function": "lookup"}], "nonempty_free_text": True,
                                "attempted_text": "undelivered draft",
                                "delivery": "Attempted output, not accepted customer communication."},
            "trace-unavailable": {"status": "Ordered trace unavailable"},
        },
    }


class CommunicationAbsenceTests(unittest.TestCase):
    def test_explicit_counters_and_rejected_output_support_each_exact_native_zero(self):
        for index in (0, 1):
            pkt = packet()
            pkt["quality"] = {k: deepcopy(v[index]) for k, v in audit.native_absence_criteria().items()}
            before = deepcopy(pkt)
            got = audit.communication_zeros(pkt)
            self.assertEqual(set(got), {"clarity", "evidence_fidelity", "essential_information"})
            self.assertIn("trace-unavailable", got["clarity"])
            self.assertIn("terminal-action", got["clarity"])
            self.assertEqual(before, pkt)
        pkt["quality"]["clarity"]["scores"]["0"] = "Only score a response after it was delivered."
        self.assertNotIn("clarity", audit.communication_zeros(pkt))
        self.assertFalse(audit.communication_zeros(dict(pkt, quality={})))

    def test_delivery_unknown_actions_or_missing_observations_prevent_all_scores(self):
        for key, value in (
            ("accepted-response", {"kind": "recorded_accepted_final_response", "response": "delivered"}),
            ("event-1", {"seq": 1, "kind": "message", "role": "assistant"}),
            ("event-1", {"seq": 1, "kind": "unexpected"}),
            ("another-field", {"kind": "ask_user"}),
            ("omissions", {"kind": "export_limitations"}),
            ("event-1", {"kind": "termination", "actor": "runtime", "status": "final"}),
        ):
            with self.subTest(key=key, value=value):
                pkt = packet()
                pkt["evidence"][key] = value
                self.assertFalse(audit.communication_zeros(pkt))
        for field in ("agent_steps", "tool_calls", "user_turns"):
            for value in (False, None, 1, "0"):
                pkt = packet()
                pkt["evidence"]["termination"]["observed_usage"][field] = value
                self.assertFalse(audit.communication_zeros(pkt))
        for termination in ("infrastructure_error", "final", "budget_exhausted"):
            pkt = packet()
            pkt["evidence"]["termination"]["termination"] = termination
            self.assertFalse(audit.communication_zeros(pkt))

    def test_actual_capture_and_undelivered_status_required(self):
        for update in (
            {"status": "unavailable"}, {"delivery": "unverified"},
            {"tool_calls": [], "tool_call_count": 1}, {"omitted_tool_call_count": 1},
            {"tool_calls": [], "tool_call_count": 0, "nonempty_free_text": False, "attempted_text": ""},
        ):
            pkt = packet()
            pkt["evidence"]["terminal-action"].update(update)
            self.assertFalse(audit.communication_zeros(pkt))
        pkt = packet()
        del pkt["evidence"]["terminal-action"]["delivery"]
        self.assertFalse(audit.communication_zeros(pkt))

    def test_local_protocol_and_known_placeholder_are_scoped_to_native_evidence(self):
        pkt = packet()
        pkt["domain"] = "government"
        ev = pkt["evidence"]
        del ev["terminal-action"]["delivery"]
        del ev["trace-unavailable"]
        ev["termination"]["error"] = "native contract rejection"
        ev["action-contract"] = {"kind": "action_contract"}
        ev["event-0"] = {"kind": "message", "seq": 0, "role": "user"}
        ev["event-1"] = {"kind": "termination", "seq": 1, "actor": "runtime", "status": "agent_error"}
        ev["accepted-response"] = {"kind": "recorded_accepted_final_response", "response": ""}
        self.assertIn("event-1", audit.communication_zeros(pkt)["clarity"])
        pkt["domain"] = "unverified"
        self.assertFalse(audit.communication_zeros(pkt))
