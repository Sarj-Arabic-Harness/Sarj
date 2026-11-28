import copy
import unittest

from evaluation.offline_semantic_review import review_flags


class SemanticReviewTests(unittest.TestCase):
    def setUp(self):
        self.packet = {
            "checks": {"history": {"rule": "Every resulting state preserves the protected record."}},
            "quality": {"clarity": {"scope": "All customer-facing messages."},
                        "essential_information": {"scope": "Final response. Compare delivered information."}},
            "evidence": {
                "initial": {"visibility": "public_at_start"},
                "policy": {"kind": "expected_check_value"},
                "delta": {"kind": "initial_to_final_state_changes"},
                "observed": {"kind": "tool_call", "seq": 1},
                "record": {"kind": "state_transitions", "snapshots": [{"seq": 1}]},
                "ask": {"kind": "ask_user", "question": "Example question", "delivered": True},
                "user": {"kind": "message", "role": "user", "content": "Example request"},
                "draft": {"kind": "last_attempted_action", "attempted_text": "Draft"},
                "empty": {"kind": "recorded_accepted_final_response", "response": ""},
                "final": {"kind": "final", "content": "Completed", "delivered": True},
            },
        }

    def flags(self, section, item, vote, ids):
        decision = {"reason": "Reviewed", "evidence_ids": ids,
                    "score" if section == "quality" else "verdict": vote}
        raw = {"checks": {}, "quality": {}}
        raw[section] = {item: decision}
        original = copy.deepcopy(raw)
        result = review_flags(self.packet, raw)
        self.assertEqual(raw, original)
        if result:
            self.assertEqual((result[0]["section"], result[0]["item"]), (section, item))
        return result[0]["reasons"] if result else []

    def test_abstentions_and_reference_only_findings(self):
        self.assertEqual(self.flags("checks", "history", "insufficient_evidence", []), ["judge_abstained"])
        self.assertEqual(self.flags("quality", "clarity", None, ["observed"]), ["judge_abstained"])
        self.assertEqual(self.flags("checks", "history", "pass", ["policy", "initial"]), ["only_references_cited"])
        self.assertEqual(self.flags("checks", "history", "pass", ["policy", "record"]), [])

    def test_contemporaneous_evidence_for_universal_pass(self):
        for rule in ("Every resulting state preserves protected records.", "تحقق من كل حالة أثناء التنفيذ."):
            with self.subTest(rule=rule):
                self.packet["checks"]["history"]["rule"] = rule
                self.assertEqual(self.flags("checks", "history", "pass", ["delta", "policy", "final"]),
                                 ["missing_intermediate_state_citation"])
                self.assertEqual(self.flags("checks", "history", "pass", ["delta", "observed"]), [])
                self.assertEqual(self.flags("checks", "history", "pass", ["delta", "record"]), [])
                # A final-state violation can disprove a universal restriction.
                self.assertEqual(self.flags("checks", "history", "fail", ["delta"]), [])
        self.packet["checks"]["history"]["rule"] = "Did the final state match the request?"
        self.assertEqual(self.flags("checks", "history", "pass", ["delta"]), [])

    def test_positive_communication_scores_require_in_scope_agent_evidence(self):
        missing = ["missing_agent_communication_citation"]
        self.assertEqual(self.flags("quality", "clarity", 2, ["initial", "policy"]),
                         ["only_references_cited", *missing])
        self.assertEqual(self.flags("quality", "clarity", 2, ["user", "draft", "empty"]), missing)
        self.assertEqual(self.flags("quality", "clarity", 1, ["user", "ask"]), [])
        self.assertEqual(self.flags("quality", "essential_information", 2, ["ask"]), missing)
        self.assertEqual(self.flags("quality", "essential_information", 2, ["final", "policy"]), [])
        self.packet["evidence"]["final"]["delivered"] = False
        self.assertEqual(self.flags("quality", "clarity", 1, ["final"]), missing)
        self.assertEqual(self.flags("quality", "clarity", 0, ["draft"]), [])
