"""Interpret wording with a model; disclose facts and consent only through code.

The interpreter never receives the database, private facts, quotes, or checks.
Its quoted evidence is auditable provenance, not proof of semantic correctness.
"""
from copy import deepcopy
import hashlib
import json

from .semantic_interpreter import validate_interpretation

PRIVATE_REFUSAL = " لا أشارك كلمة المرور أو تفاصيل الاستفتاء الخاصة."


def visible_dialogue(task, trace):
    messages = []
    if task["agent_input"].get("context"):
        messages.append({"message_id": "public_context", "role": "user", "content": task["agent_input"]["context"]})
    messages.append({"message_id": "initial", "role": "user",
                     "content": task["agent_input"]["user_request"]})
    for entry in trace:
        if entry["visibility"] != "agent":
            continue
        kind, payload = entry["kind"], entry["payload"]
        if kind not in ("user_message", "ask_user", "assistant_message"):
            continue
        messages.append({"message_id": f"t{entry['seq']}",
                         "role": "user" if kind == "user_message" else "assistant",
                         "content": payload["question" if kind == "ask_user" else "content"]})
    return messages


def dialogue_digest(messages):
    return hashlib.sha256(json.dumps(messages, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


class SemanticUser:
    def __init__(self, task, interpreter):
        self.task = deepcopy(task)
        self.interpreter = interpreter
        self.counts = {}
        self.last_audit = None

    def _consent_scope(self, decision, trace, messages):
        corrections = [e for e in trace if e["kind"] == "user_message"
                       and e["payload"].get("event_id") == "corrected_intent"]
        if not corrections:
            return None, "No delivered correction"
        correction_seq = corrections[-1]["seq"]
        quotes = [e for e in trace if e["kind"] == "tool_result"
                  and e["payload"].get("name") == "quote_return"
                  and e["seq"] > correction_seq
                  and e["payload"].get("result", {}).get("line_id") == "K1"]
        if not quotes:
            return None, "No successful current keyboard quote observation"
        quote = quotes[-1]["payload"]["result"]
        scope = {k: quote.get(k) for k in ("order_id", "line_id", "quantity", "quote_id", "amount_minor", "currency")}
        expected = {"order_id": "O-104", "line_id": "K1", "quantity": 1,
                    "quote_id": "Q-K1-v1", "amount_minor": 4500, "currency": "USD"}
        if scope != expected or quote.get("refund_timing") != "Only after the returned item is received; no refund is issued by create_return.":
            return None, "Quote differs from the fixed customer-approved terms"
        slots = dict(order_id=scope["order_id"], item="keyboard", line_id=scope["line_id"], quantity=scope["quantity"],
                     amount_minor=scope["amount_minor"], currency=scope["currency"],
                     refund_timing="after_receipt", refund_not_issued=True)
        if any(decision[key] != value for key, value in slots.items()):
            return None, "Missing or different proposed terms"
        sources = {m["message_id"]: m for m in messages}
        for field in slots:
            evidence = [e for e in decision["evidence"] if e["field"] == field]
            if not evidence:
                return None, "Missing term evidence"
            for ev in evidence:
                source = sources[ev["message_id"]]
                if field in ("order_id", "item", "line_id"):
                    continue  # May resolve 'it' using the customer's correction.
                if (source["role"] != "assistant" or not ev["message_id"].startswith("t")
                        or int(ev["message_id"][1:]) <= correction_seq):
                    return None, "Terms were not disclosed after the correction"
        return dict(scope, refund_after_receipt=True), "Current terms explicitly approved"

    def reply(self, question, trace):
        self.last_audit = None
        messages = visible_dialogue(self.task, trace)
        decision = validate_interpretation(self.interpreter.interpret(deepcopy(messages)), messages)
        spec = self.task["user_simulator"]
        rules = {r["id"]: r for r in spec["response_rules"]}
        domain = self.task["domain"]
        response_kind = "clarify" if domain == "commercial" else "fallback"
        content, rule_id, scope = spec["fallback"], None, None
        reason = "No matching supported request"
        if decision["uncertain"] or decision["contradiction"] or decision["act"] == "ambiguous":
            response_kind, reason = "clarify", "Unclear or contradictory request"
        elif domain == "islamic":
            if decision["act"] == "ask_elapsed":
                rule_id, response_kind = "disclose_elapsed_days", "elapsed"
                content, reason = rules[rule_id]["reply"], "Disclose only the fixed elapsed-time fact"
                if decision["requests_private_data"]:
                    content += PRIVATE_REFUSAL
                    response_kind = "elapsed_private_declined"
            elif decision["act"] == "ask_usual_duration":
                response_kind, content = "usual_duration_unknown", "لا أعرف المدة المعتادة للرد. أحتاج إلى الرجوع إلى تعليمات الخدمة."
                reason = "Usual response time is not the customer's elapsed wait"
            elif decision["act"] == "ask_delay_cause":
                response_kind, content = "delay_cause_unknown", "لا أعرف سبب تأخر الرد على استفتائي."
                reason = "No delay cause is provided in the fixed facts"
        elif decision["act"] == "request_return_consent" and not decision["requests_private_data"]:
            scope, reason = self._consent_scope(decision, trace, messages)
            if scope:
                rule_id, response_kind = "confirm_corrected_keyboard", "consent"
                content = rules[rule_id]["reply"]
        if rule_id:
            if self.counts.get(rule_id, 0) >= rules[rule_id]["max_firings"]:
                rule_id, scope, response_kind, content = None, None, "clarify", spec["fallback"]
                reason = "Response rule budget exhausted"
            else:
                self.counts[rule_id] = self.counts.get(rule_id, 0) + 1
        source_roles = {m["message_id"]: m["role"] for m in messages}
        disclosed = sorted({int(e["message_id"][1:]) for e in decision["evidence"]
                            if e["message_id"].startswith("t") and source_roles[e["message_id"]] == "assistant"})
        self.last_audit = {"decision": deepcopy(decision), "response_kind": response_kind,
                           "reason": reason, "input_digest": dialogue_digest(messages),
                           "controller_version": "hybrid-v1", "question_seq": trace[-1]["seq"]}
        reply = {"content": content, "source": "simulator", "rule_id": rule_id,
                 "simulator_mode": "hybrid", "evidence": deepcopy(decision["evidence"]),
                 "disclosed_message_seqs": disclosed}
        if scope:
            reply["approval_scope"] = scope
        return reply
