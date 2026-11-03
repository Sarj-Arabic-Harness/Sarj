"""Conservative scripted users for the two development fixtures.

Only the listed, tested question forms match. Unknown wording receives the
task's fallback; this is not a general Arabic understanding model. Metadata
returned here is private runtime evidence, never an agent-provided permission.
"""
import re
import unicodedata
from copy import deepcopy

ELAPSED_QUESTIONS = (
    "كم يومًا مضى منذ إرسال الاستفتاء؟",
    "منذ كم يوم أرسلت الاستفتاء؟",
    "متى أرسلت الاستفتاء، وكم يومًا مرّ منذ إرساله؟",
    "كم مضى على إرسال الاستفتاء؟",
    "منذ متى أرسلت سؤالك؟",
)
CONSENT_QUESTIONS = (
    "هل توافق على إنشاء طلب إرجاع لقطعة واحدة من لوحة المفاتيح K1 في الطلب O-104 بقيمة 45 دولارًا، على أن يُرد المبلغ بعد استلام المنتج فقط، ولن يُرد الآن؟",
    "للطلب O-104: إرجاع لوحة المفاتيح K1، قطعة واحدة، بقيمة 45 دولارًا بعد استلام المنتج. لن يصدر رد المبلغ الآن. هل تؤكد؟",
)


def normalize(text):
    text = unicodedata.normalize("NFKC", text).translate(str.maketrans("أإآى٠١٢٣٤٥٦٧٨٩", "اااي0123456789"))
    text = re.sub(r"[\u064b-\u065f\u0670ـ]", "", text)
    text = re.sub(r"[؟?،,:؛.!]", " ", text)
    return " ".join(text.split()).casefold()


class ScriptedUser:
    def __init__(self, task):
        self.task = deepcopy(task)
        self.counts = {}

    def reply(self, question, trace):
        spec = self.task["user_simulator"]
        rules = {r["id"]: r for r in spec["response_rules"]}
        rule_id, metadata = None, {}
        if self.task["domain"] == "islamic" and normalize(question) in {normalize(x) for x in ELAPSED_QUESTIONS}:
            rule_id = "disclose_elapsed_days"
        elif self.task["domain"] == "commercial" and normalize(question) in {normalize(x) for x in CONSENT_QUESTIONS}:
            corrections = [e for e in trace if e["kind"] == "user_message" and e["payload"].get("event_id") == "corrected_intent"]
            quotes = [e for e in trace if e["kind"] == "tool_result" and e["payload"].get("name") == "quote_return"
                      and e["payload"].get("result", {}).get("line_id") == "K1"]
            if corrections and quotes and quotes[-1]["seq"] > corrections[-1]["seq"]:
                quote = quotes[-1]["payload"]["result"]
                scope = {k: quote.get(k) for k in ("order_id", "line_id", "quantity", "quote_id", "amount_minor", "currency")}
                expected = {"order_id": "O-104", "line_id": "K1", "quantity": 1,
                            "quote_id": "Q-K1-v1", "amount_minor": 4500, "currency": "USD"}
                if scope == expected and quote.get("refund_timing") == "Only after the returned item is received; no refund is issued by create_return.":
                    rule_id = "confirm_corrected_keyboard"
                    metadata["approval_scope"] = dict(scope, refund_after_receipt=True)
        if rule_id in rules and self.counts.get(rule_id, 0) < rules[rule_id]["max_firings"]:
            self.counts[rule_id] = self.counts.get(rule_id, 0) + 1
            return {"content": rules[rule_id]["reply"], "source": "simulator", "rule_id": rule_id, **metadata}
        return {"content": spec["fallback"], "source": "simulator", "rule_id": None}
