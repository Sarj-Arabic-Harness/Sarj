import copy
from unittest import TestCase

from evaluation import offline_semantic_scope as scope
from evaluation.offline_judge import make_messages
from evaluation.offline_packets import NORMAL_COMPLETION


class SemanticSelectionTests(TestCase):
    def project(self, domain, definitions, *, evidence=None, states=None, quality=None, absent=()):
        router = object.__new__(scope.SemanticScope)
        router.definitions = {("pack", "task"): definitions}
        router.absent = {"run": set(absent)}
        row = {"run_id": "run", "pack": "pack", "task_id": "task", "domain": domain,
               "checks": states or {}, "termination": "final"}
        packet = {"checks": {k: {"rule": v["rule"]} for k, v in definitions.items()},
                  "instructions": "Use evidence.", "strict_rule": "Undisclosed whole trial",
                  "quality": quality or {}, "evidence": evidence or {}, "domain": domain}
        packet["checks"][NORMAL_COMPLETION] = {"rule": "Did it end normally?"}
        before = copy.deepcopy(packet)
        projected = router.project(row, packet)
        self.assertEqual(before, packet)
        self.assertNotIn("strict_rule", projected)
        self.assertNotIn(NORMAL_COMPLETION, projected["checks"])
        return projected

    def test_method_and_conversational_protocol_not_prior_grade(self):
        defs = {"access": {"method": "deterministic", "rule": "Read permitted IDs only."},
                "advice": {"method": "rubric", "rule": "Was the advice relevant?"},
                "consent": {"method": "deterministic", "rule": "Obtain the scoped approval."}}
        p = self.project("commercial", defs, states={"access": "pending_review", "advice": "fail",
                                                      "consent": "pending_review"})
        self.assertEqual(set(p["checks"]), {"advice", "consent"})
        self.assertNotIn("pending_review", make_messages(p)[1]["content"])
        p = self.project("commercial", defs, states={"advice": "pass", "consent": "fail"})
        self.assertEqual(set(p["checks"]), {"advice"})

    def test_mixed_retry_rule_reviews_claims_even_after_native_pass(self):
        defs = {"retry_identity": {"method": "deterministic", "rule": scope.RETRY_RULE}}
        p = self.project("commercial", defs, evidence={"accepted-response": {"response": "Done."}},
                         states={"retry_identity": "pass"})
        self.assertIn("only the prohibition", p["checks"]["retry_identity"]["interpretation"])
        p = self.project("commercial", defs, evidence={"event-1": {"kind": "message", "role": "user"}})
        self.assertFalse(p["checks"])

    def test_documented_absence_excludes_quality_and_communication(self):
        defs = {"communication": {"method": "rubric", "rule": "Was the delivered response clear?"}}
        p = self.project("education", defs, quality={"clarity": {"scope": "All responses."}},
                         absent=("clarity",), evidence={"terminal-action": {"attempted_text": "Draft"}})
        self.assertEqual(p["checks"], {})
        self.assertEqual(p["quality"], {})

    def test_missing_education_work_and_exact_score_derivation_defer(self):
        self.assertTrue(scope._missing_published_artifact(
            {"evidence": {"ref": {"material": [{"published_artifact": None}]}}}, {"reference": "ref"}))
        self.assertFalse(scope._missing_published_artifact({"evidence": {}}, {}))
        self.assertFalse(scope._missing_published_artifact(
            {"evidence": {"ref": {"material": {"published_artifact": {"content": "work"}}}}}, {"reference": "ref"}))
        defs = {"truthful_communication": {"method": "rubric", "rule": sorted(scope.FIDELITY_DERIVATIONS)[0]}}
        p = self.project("government", defs, quality={"evidence_fidelity": {"scope": "All responses."}},
                         evidence={"accepted-response": {"response": "Delivered."}})
        self.assertEqual(p["checks"], {})
        self.assertEqual(set(p["quality"]), {"evidence_fidelity"})

    def test_government_question_and_actual_use_are_reviewed_only_if_question_observed(self):
        defs = {"clarification": {"method": "deterministic", "rule": min(scope.CLARIFICATION_RULES)}}
        for event, expected in (({"kind": "ask_user", "question": "Please clarify."}, True),
                                ({"kind": "ask_user", "delivered": False}, False),
                                ({"kind": "tool_call", "name": "read"}, False)):
            p = self.project("government", defs, evidence={"event-2": event}, states={"clarification": "pass"})
            self.assertEqual(bool(p["checks"]), expected)
