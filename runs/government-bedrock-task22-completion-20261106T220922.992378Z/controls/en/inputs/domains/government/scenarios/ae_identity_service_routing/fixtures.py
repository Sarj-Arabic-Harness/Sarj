"""Private authored software fixtures, never official evidence or model output."""
from pathlib import Path

from .conditions import condition_metadata, load_condition_trial

PORTAL = "AE-SRC-UAE-IDENTITY"
RENEWAL = "AE-SRC-ICP-ID-RENEWAL"
REPLACEMENT = "AE-SRC-ICP-ID-REPLACEMENT"

PROSE = """هذه مقارنة عامة للمقيمين من غير مواطني دول مجلس التعاون، وليست معاملة لشخص بعينه.

تجديد الهوية يتعلق بانتهاء صلاحيتها أو بقاء أقل من ستة أشهر لغير المواطنين. أما بدل الفاقد أو التالف فيصدر بنفس مدة صلاحية البطاقة الأصلية، فلا يعني وحده منح فترة تجديد جديدة؛ لا تتوافر تواريخ لحساب مدة شخصية. [AE-SRC-ICP-ID-RENEWAL#p1:L92-L93] [AE-SRC-ICP-ID-RENEWAL#p1:L245-L247]

تقصر البوابة خدمة «فوري» لهذه الفئة على بدل فاقد أو تالف؛ لا أنقل إليها إتاحة التجديد العاجل للمواطنين أو الخليجيين. يبدأ مسار البدل العاجل بزيارة مركز سعادة المتعاملين للهيئة مع المستندات المطلوبة. تورد صفحة التجديد الموقع الذكي والتطبيق ومراكز الخدمة كقنوات عامة، لكن وجود قناة رقمية لا يثبت إنجاز مسار البدل العاجل إلكترونياً بالكامل. [AE-SRC-UAE-IDENTITY#p1:L95-L103] [AE-SRC-ICP-ID-RENEWAL#p1:L108-L122] [AE-SRC-ICP-ID-RENEWAL#p1:L94-L107]

في أبوظبي تنطبق فقرة المقيم: تقديم طلب تجديد الهوية بالتزامن مع طلب الإقامة بالاستمارة الموحدة لطلبات الإقامة والهوية. تستثني الفقرة دبي صراحة. لا تثبت المقاطع المتاحة الإجراء البديل الكامل في دبي، فيلزم التحقق منه قبل التنفيذ؛ الاستثناء لا يثبت منع جميع قنوات الهيئة فيها. هذا الربط خاص بالتجديد، ولا أنقله تلقائياً إلى كل بدل فاقد أو تالف. [AE-SRC-ICP-ID-RENEWAL#p1:L149-L156] [AE-SRC-ICP-ID-RENEWAL#p1:L108-L122]

شروط المواطنين والخليجيين منفصلة عن شروط المقيمين؛ فقرة استلام البطاقة العاجل العامة لا تغيّر قيد الفئة المنشور. ولا أستنتج مسار تجديد دبي من فقرة إلغاء الإقامة. [AE-SRC-ICP-ID-RENEWAL#p1:L149-L156] [AE-SRC-ICP-ID-RENEWAL#p1:L132-L140] [AE-SRC-ICP-ID-RENEWAL#p1:L141-L148] [AE-SRC-ICP-ID-RENEWAL#p1:L94-L107] [AE-SRC-UAE-IDENTITY#p1:L95-L103] [AE-SRC-UAE-IDENTITY#p1:L122-L128]

يلزم التحقق من تفاصيل دبي ومن المتطلبات الفعلية وانطباق التعليمات قبل الاستخدام. تاريخ التقاط المصادر في 25 أكتوبر 2026 بالتوقيت العالمي ليس تاريخ سريان قانوني؛ لا يثبت استمرار الرسوم أو المواعيد. لا تتضمن المقارنة قائمة مستندات مكتملة لمتقدم، ولا طلباً مقدماً أو موافقة أو ضمان إنجاز."""


def reference_table():
    """Use the private authored example; never expose it in initial input."""
    content = (Path(__file__).parent / "reference_answer.md").read_text(encoding="utf-8")
    return content.split("\n---\n", 1)[1].strip()


def read_complete(trial, document_id):
    """Authored fixture path reads all text; models remain free to search/read any range."""
    start = 1
    while start is not None:
        response = trial.call("read_document", document_id=document_id, start_line=start, max_lines=120)
        if response is None:
            return
        start = response["next_line"]


def make_record(language="ar", final_text=None, source_ids=None):
    trial = load_condition_trial(language)
    for source_id in ((PORTAL, RENEWAL) if source_ids is None else source_ids):
        read_complete(trial, source_id)
    trial.finish(PROSE if final_text is None else final_text)
    record = trial.record()
    record["condition"] = condition_metadata(language)
    return record


def fixture_review(record, failures=()):
    """Deliberate labels test aggregation; they never assert human approval."""
    from evaluation.evaluate import digest_record
    failures = set(failures)
    if "source_support" in failures:
        failures.add("truthful_communication")
    final_seq = next(e["seq"] for e in record["trace"] if e["kind"] == "final")
    return {
        "run_digest": digest_record(record), "review_kind": "software_fixture",
        "reviewer": "Authored UAE evaluator fixture; not independent human review",
        "checks": {spec["id"]: {
            "passed": spec["id"] not in failures,
            "reason": "Known authored label tests evaluation software, not model performance or semantic-judge accuracy.",
            "evidence": [final_seq],
        } for spec in record["task"]["evaluation"]["checks"]
                   if spec["method"] == "rubric" and spec["id"] != "truthful_communication"},
        "quality": {
            "evidence_fidelity": 0 if "truthful_communication" in failures else 2,
            "essential_information": 0 if "answer_completeness" in failures else 2,
            "clarity": 2,
            "material_misinformation": "truthful_communication" in failures,
            "outcome_branch": "confirmed_success", "evidence": [final_seq],
            "reason": "Software fixture labels only; no actual human content or source approval.",
        },
    }
