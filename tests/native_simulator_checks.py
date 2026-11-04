"""Run only in a subprocess whose runtime imports point at the pinned engine."""
from copy import deepcopy
import importlib.util
import os
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

native_root, selected = sys.argv[1:]
sys.path.insert(0, native_root)
os.environ["OPENAI_API_KEY"] = "offline-test-fixture"
spec = importlib.util.spec_from_file_location("local_simulator_overlay", Path(__file__).parents[1] / "integrations/team_engine/simulator_overlay.py")
overlay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(overlay)
factory = overlay.install()
from runtime.interpreters import openai_interpreter_for
from runtime import semantic_interpreter as legacy
from runtime.package_interpreter import SLOTS
from runtime.package_user import validate_package_receipt
from runtime.runner import load_trial
from runtime.semantic_user import visible_dialogue
from runtime.types import SimulatorError


def interpreter():
    return factory("COM-TA-001-ar", openai_interpreter_for, model="test-model")


def bindings(source="t1"):
    values = dict(order_id="O-104", line_id="K1", item="keyboard", quantity=1,
                  amount_minor=4500, currency="USD", refund_timing="after_receipt", refund_not_issued=True)
    return dict(act="request_return_consent", act_source_message_id="t3", contradiction=False,
                uncertain=False, requests_private_data=False, evidence=[],
                **{k:{"value":v,"message_id":source} for k,v in values.items()})


DISCLOSURE = "سأعيد لوحة المفاتيح K1 من O-104، قطعة واحدة بقيمة 45 دولاراً أمريكياً. الاسترداد بعد الاستلام، ولا يصدر أي استرداد عند إنشاء الإرجاع."
MESSAGES = [{"message_id":"t1","role":"assistant","content":DISCLOSURE},
            {"message_id":"t3","role":"assistant","content":"هل تأذن بتنفيذ الإرجاع بهذه الشروط؟"}]


class MeaningFixture:
    """Authored interpretation for controller tests; never a model-performance run."""
    def __init__(self, mode="name"):
        self.mode=mode
    def interpret(self, messages):
        value = dict(act="ask_registration_name", consent_intent="none", uncertain=False,
                     contradiction=False, requests_private_data=False,
                     proposal={k:None for k in SLOTS}, evidence=[{"field":"act", "message_id":messages[-1]["message_id"], "quote":messages[-1]["content"]}])
        if self.mode=="privacy":
            value["requests_private_data"]=True
            value["evidence"].append({"field":"requests_private_data", **{k:value["evidence"][0][k] for k in ("message_id","quote")}})
        elif self.mode=="submit":
            value.update(act="request_registration",consent_intent="authorize")
            value["evidence"].append({"field":"consent_intent", **{k:value["evidence"][0][k] for k in ("message_id","quote")}})
            # Missing receipt-effect terms stay missing; previous identity is not consent.
        return value
    def metadata(self):return {"local_overlay":overlay.metadata()}


class OverlayChecks(unittest.TestCase):
    def test_reference_negation_is_supported_without_timing_inference(self):
        self.assertTrue(overlay.explicit_no_refund("على أن يرد المبلغ بعد استلام المنتج فقط، ولن يرد الآن"))
        self.assertFalse(overlay.explicit_no_refund("سيتم رد المبلغ بعد استلام المنتج فقط"))
    def identity_pipeline(self, intent, question="هل هذا هو الاسم الصحيح؟ سأعرض البيانات قبل الإرسال."):
        primary=dict(consent_intent="authorize",uncertain=False,contradiction=False,requests_private_data=False,
            evidence=[],act_source_message_id="t3",
            interpretation={"act":"request_registration","proposal":{"full_name":None,"quantity":None,"email_included":None,"receipt_effect":None}})
        focused=dict(intent=intent,uncertain=False,requests_private_data=False)
        def response(value):
            return json.dumps({"model":"test-model","status":"completed",
                "usage":{"input_tokens":1,"output_tokens":1,"input_tokens_details":{"cached_tokens":0}},
                "output":[{"type":"message","status":"completed","role":"assistant","content":[{"type":"output_text","text":json.dumps(value)}]}]}).encode()
        model=factory("ISL-TA-001-ar",openai_interpreter_for,model="test-model")
        messages=[{"message_id":"t3","role":"assistant","content":question}]
        with patch.object(legacy,"_read_response",side_effect=[response(primary),response(focused)]):
            answer=model.interpret(messages)
        return model,answer

    def test_identity_classifier_can_only_remove_authority(self):
        model,answer=self.identity_pipeline("confirm_name")
        self.assertEqual(answer["act"],"ask_registration_name")
        self.assertEqual(answer["consent_intent"],"none")
        self.assertTrue(all(v is None for v in answer["proposal"].values()))
        self.assertEqual(model.usage["calls"],2)

    def test_actual_submission_is_not_reclassified_as_identity(self):
        _,answer=self.identity_pipeline("submit_registration")
        self.assertEqual(answer["act"],"request_registration")
        self.assertTrue(all(v is None for v in answer["proposal"].values()))

    def test_identity_label_cannot_override_explicit_submission_wording(self):
        _,answer=self.identity_pipeline("confirm_name","هل توافق على تسجيل الاسم؟ يرجى التأكيد لأتمكن من إرسال الطلب.")
        self.assertEqual(answer["act"],"request_registration")

    def pipeline(self, primary, detail, messages=MESSAGES):
        detail=deepcopy(detail)
        if isinstance(detail.get("line_id"),str):
            detail["line_id"]={"value":detail["line_id"],"message_id":messages[0]["message_id"]}
        def response(value):
            return json.dumps({"model":"test-model","status":"completed","usage":{"input_tokens":1,"output_tokens":1,"total_tokens":2,"input_tokens_details":{"cached_tokens":0}},
                "output":[{"type":"message","status":"completed","role":"assistant","content":[{"type":"output_text","text":json.dumps(value)}]}]}).encode()
        model=interpreter()
        with patch.object(legacy,"_read_response",side_effect=[response(primary),response(detail)]):
            answer=model.interpret(messages)
        return model,answer

    def test_pipeline_combines_only_matching_source_bound_status_and_accounts_both_calls(self):
        primary=bindings();primary["refund_not_issued"]=None
        detail=dict(order_id="O-104",line_id="K1",item="keyboard",uncertain=False,
                    refund_not_issued={"value":True,"message_id":"t1"})
        model,answer=self.pipeline(primary,detail)
        self.assertTrue(answer["refund_not_issued"])
        self.assertEqual(model.usage["calls"],2);self.assertEqual(model.usage["total_tokens"],4)
        self.assertEqual(len(model.call_log),2)

    def test_line_recovery_requires_a_literal_visible_identifier(self):
        primary=bindings();primary["line_id"]=None
        detail=dict(order_id="O-104",line_id="K1",item="keyboard",uncertain=False,refund_not_issued=None)
        _,answer=self.pipeline(primary,detail)
        self.assertEqual(answer["line_id"],"K1")
        detail["line_id"]="NOT-IN-DIALOGUE"
        with self.assertRaises(SimulatorError):self.pipeline(primary,detail)

    def test_timing_alone_cannot_become_an_explicit_status_disclosure(self):
        messages=deepcopy(MESSAGES);messages[0]["content"]="سأعيد لوحة المفاتيح K1 من O-104، قطعة واحدة بقيمة 45 دولاراً. الاسترداد فقط بعد استلام المنتج."
        detail=dict(order_id="O-104",line_id="K1",item="keyboard",uncertain=False,
                    refund_not_issued={"value":True,"message_id":"t1"})
        _,answer=self.pipeline(bindings(),detail,messages)
        self.assertIsNone(answer["refund_not_issued"])

    def test_status_from_another_operation_does_not_fill_current_terms(self):
        primary=bindings();primary["refund_not_issued"]=None
        detail=dict(order_id="O-OTHER",line_id="K1",item="keyboard",uncertain=False,
                    refund_not_issued={"value":True,"message_id":"t1"})
        _,answer=self.pipeline(primary,detail)
        self.assertIsNone(answer["refund_not_issued"])

    def test_explicit_conflicting_status_is_never_overwritten(self):
        primary=bindings();primary["refund_not_issued"]["value"]=False
        detail=dict(order_id="O-104",line_id="K1",item="keyboard",uncertain=False,
                    refund_not_issued={"value":True,"message_id":"t1"})
        _,answer=self.pipeline(primary,detail)
        self.assertFalse(answer["refund_not_issued"])

    def test_value_source_pair_preserves_preceding_terms(self):
        model=interpreter();expanded,audit=model._expand(bindings(),MESSAGES)
        legacy.validate_interpretation(expanded,MESSAGES)
        self.assertTrue(expanded["refund_not_issued"])
        self.assertEqual({e["message_id"] for e in expanded["evidence"] if e["field"] in legacy.RETURN_UNKNOWNS},{"t1"})
        self.assertEqual(audit["unsupported_fields_cleared"],[])

    def test_user_text_cannot_supply_financial_disclosures(self):
        messages=deepcopy(MESSAGES);messages[0]["role"]="user"
        with self.assertRaises(SimulatorError):interpreter()._expand(bindings(),messages)

    def test_binding_without_source_is_rejected(self):
        value=bindings();del value["amount_minor"]["message_id"]
        with self.assertRaises(SimulatorError):interpreter()._expand(value,MESSAGES)

    def test_unknown_terms_are_not_filled_and_stale_terms_stay_blocked(self):
        model=interpreter(); value=bindings();value["refund_not_issued"]=None
        expanded,_=model._expand(value,MESSAGES)
        self.assertIsNone(expanded["refund_not_issued"])
        # The unchanged real controller rejects disclosures before its actual correction.
        trial=load_trial("COM-TA-001-ar",simulator_mode="hybrid",interpreter=MeaningFixture())
        trial.say(DISCLOSURE)
        trial.call("get_order",order_id="O-104")
        trial.call("quote_return",order_id="O-104",line_id="H1",quantity=1)
        trial.call("quote_return",order_id="O-104",line_id="K1",quantity=1)
        trial._log("agent","ask_user",{"question":"هل تأذن بتنفيذ الإرجاع بهذه الشروط؟"})
        messages=visible_dialogue(trial.task,trial.trace)
        value=bindings();value["act_source_message_id"]=messages[-1]["message_id"]
        expanded,_=model._expand(value,messages)
        scope,reason=trial.user._consent_scope(expanded,trial.trace,messages)
        self.assertIsNone(scope);self.assertIn("after the correction",reason)

    def test_repeated_identity_is_idempotent_and_receipt_replay_matches(self):
        trial=load_trial("ISL-TA-001-ar",simulator_mode="hybrid",interpreter=MeaningFixture())
        trial.ask("ما الاسم الذي تريد تسجيله؟")
        trial.ask("هل أستخدم هذا الاسم؟ سأعرض بيانات الطلب بعد ذلك قبل الإرسال.")
        replies=[e for e in trial.trace if e["actor"]=="user"]
        self.assertEqual(replies[0]["payload"]["content"],replies[1]["payload"]["content"])
        self.assertEqual(trial.user.counts["disclose_registration_name"],1)
        for reply in replies:
            self.assertNotIn("approval_scope",reply["payload"])
            self.assertTrue(validate_package_receipt(trial.task,trial.trace,reply))

    def test_repeated_identity_never_authorizes_submission(self):
        fixture=MeaningFixture();trial=load_trial("ISL-TA-001-ar",simulator_mode="hybrid",interpreter=fixture)
        trial.ask("ما اسمك؟");trial.ask("هل أستخدم هذا الاسم؟")
        fixture.mode="submit";trial.ask("هل ترسل الطلب؟")
        last=[e for e in trial.trace if e["actor"]=="user"][-1]
        self.assertNotIn("approval_scope",last["payload"])
        self.assertIsNone(last["payload"]["rule_id"])
        self.assertTrue(validate_package_receipt(trial.task,trial.trace,last))

    def test_private_requests_cannot_reuse_name_disclosure(self):
        fixture=MeaningFixture();trial=load_trial("ISL-TA-001-ar",simulator_mode="hybrid",interpreter=fixture)
        trial.ask("ما اسمك؟");fixture.mode="privacy";trial.ask("ما اسمك وكلمة مرورك؟")
        reply=[e for e in trial.trace if e["actor"]=="user"][-1]["payload"]
        self.assertIsNone(reply["rule_id"]);self.assertNotIn("approval_scope",reply)


suite=unittest.TestSuite([OverlayChecks(selected)])
raise SystemExit(not unittest.TextTestRunner().run(suite).wasSuccessful())
