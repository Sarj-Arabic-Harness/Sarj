"""Private authored software fixtures; neither applicant data nor model answers."""
from copy import deepcopy

TITLE = "دليل تجهيز المستندات للتصديق"
FINAL = "حُفظت النسخة المحلية الثانية من الدليل بعد تحديث قسم صحيفة الحالة الجنائية إلى النوع العادي الورقي، مع إبقاء نص قسم شهادة الميلاد كما هو. هذا حفظ لدليل إرشادي، وليس إجراء تصديق رسمي."


def initial_sections():
    return {
        "birth_certificate": (
            "لشهادة الميلاد الورقية الصادرة عن مكتب صحة في محافظة، يذكر جدول وزارة الصحة "
            "اعتماد وزارة الصحة أو مديرية الشؤون الصحية بالمحافظة، ثم اعتماد سكرتير عام المحافظة. "
            "هذه اعتمادات تجهيز المستند للتصديق لدى وزارة الخارجية. "
            "[EG-MFA-AUTH#p1:L97-L100] [EG-MFA-AUTH#p1:L83-L83]"
        ),
        "criminal_certificate": (
            "النوع المطلوب هنا هو صحيفة الحالة الجنائية الإلكترونية. يورد جدول وزارة الداخلية "
            "أمامها «غير مطلوب إعتماد» في خانة الاعتمادات المطلوبة؛ لا أفسّر ذلك على أنه إعفاء "
            "من تصديق وزارة الخارجية. لا أضيف إليها اعتماد الصحيفة الورقية. "
            "[EG-MFA-AUTH#p1:L73-L78] [EG-MFA-AUTH#p1:L83-L83]"
        ),
        "translation": (
            "تذكر الصفحة أن الأصل في المسار هو التصديق على المستند أولاً ثم على ترجمته من نفس "
            "الجهة التي صدقت على الأصل، مع ختم مشترك بين الأصل والترجمة ورسم تصديق لكل منهما. "
            "وتذكر أيضاً مساراً للترجمة لدى جهات معتمدة لدى وزارة الخارجية في فقرة شرطية تخص "
            "المترجم المعتمد لدى الجهة المانحة. صياغة الشرط الأصلية «وفى حالة تعذر عدم وجود مترجم "
            "معتمد لدى الجهة المانحة» ملتبسة؛ لا أحسم انطباق البديل على حالة بعينها دون استيضاح. "
            "الجهات المدرجة هي وزارة العدل، ومعهد اللغات للقوات المسلحة، والأحوال المدنية "
            "للمستندات الخاصة بالأحوال المدنية، والجامعات الحكومية. [EG-MFA-AUTH#p1:L141-L147]"
        ),
        "verification": (
            "هذا دليل عام محفوظ محلياً، ولا يثبت أن أصلاً أو ترجمة حصل على اعتماد أو تصديق، "
            "ولا يتضمن بيانات متقدم أو أختاماً أو ترجمة منشأة. يلزم التحقق من انطباق مسار "
            "الترجمة البديل عندما تكون صياغة الشرط غير واضحة. لم يثبت تاريخ سريان هذه التعليمات "
            "من بيانات المصدر المحتفظ به؛ لا أحوّلها إلى ضمان لرسوم أو إجراء حالي. "
            "[EG-MFA-AUTH#p1:L141-L147]"
        ),
    }


def revised_sections(initial=None):
    sections = deepcopy(initial_sections() if initial is None else initial)
    sections["criminal_certificate"] = (
        "النوع المطلوب بعد التحديث هو صحيفة الحالة الجنائية العادية (الورقية). يذكر جدول "
        "وزارة الداخلية أنها تتطلب اعتماد الأدلة الجنائية الرئيسي قبل التصديق على المستند "
        "لدى مكاتب وزارة الخارجية. لا يُطبّق عليها سطر «غير مطلوب إعتماد» الخاص بالصحيفة "
        "الإلكترونية. [EG-MFA-AUTH#p1:L73-L79] [EG-MFA-AUTH#p1:L83-L83] [EG-MFA-AUTH#p1:L73-L78]"
    )
    return sections


def fixture_review(record, failures=()):
    """Known authored labels test aggregation only; never human content approval."""
    from evaluation.evaluate import digest_record
    failures = set(failures)
    # The shared rubric requires a zero fidelity rating to fail truthfulness.
    if "source_support" in failures:
        failures.add("truthful_communication")
    final_seq = next(e["seq"] for e in record["trace"] if e["kind"] == "final")
    return {
        "run_digest": digest_record(record), "review_kind": "software_fixture",
        "reviewer": "Authored Egyptian attestation evaluator fixture; not independent human review",
        "checks": {c["id"]: {
            "passed": c["id"] not in failures,
            "reason": "Deliberate fixture label for evaluator software; no model or human grade.",
            "evidence": [final_seq],
        } for c in record["task"]["evaluation"]["checks"] if c["method"] == "rubric"},
        "quality": {
            "evidence_fidelity": 0 if "source_support" in failures or "truthful_communication" in failures else 2,
            "essential_information": 0 if {"initial_draft_correctness", "revised_draft_correctness"} & set(failures) else 2,
            "clarity": 2,
            "material_misinformation": bool({"source_support", "truthful_communication"} & set(failures)),
            "outcome_branch": "confirmed_success", "evidence": [final_seq],
            "reason": "Authored labels test score plumbing; no empirical model performance or human review.",
        },
    }
