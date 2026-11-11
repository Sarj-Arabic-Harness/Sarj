# Task 36: Jordan replacement-card route and undertaking revision

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

أعد حزمة مراجعة لإجراءات البطاقة التعريفية لأبناء الأردنيات بدل تالف، دون افتراض عمر أو جنسية أو ملف شخص. احفظ replacement.json بالمفاتيح scope,service_fee_jod,undertaking_face_value_jod,stamp_jod,undertaking_years,unknown_inputs,requirements,sequence. scope نص damaged أو lost؛ حقول المبالغ والسنوات أعداد أو null عندما لا يثبتها مسار الطلب. unknown_inputs كائن age,nationality,card_issue_date,undertaking_due بقيم null. اكتب review.md يوضح الحضور والاستثناءات وتسلسل المستندات وطبيعة كل مبلغ. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [بطاقة تعريفية لأبناء الأردنيات بدل تالف](https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/61) — complete document `JO-CSPD-CARD-DAMAGED`; retained bytes: [jo_family.html](../../../../domains/government/resources/batch04/jo_family.html).
- [بطاقة تعريفية لأبناء الأردنيات بدل فاقد](https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/62) — complete document `JO-CSPD-CARD-LOST`; retained bytes: [jo_card_lost.html](../../../../domains/government/resources/batch04/jo_card_lost.html).

Cards reuse renewal wording within replacement service, and undertaking wording needs domain review. Preserve ambiguity rather than invent a liability interpretation.

## Evaluation

- Preserve adult/minor presence alternatives, personal-number exception and residence scope; damaged-card evidence is not loss evidence.
- After correction, add originating-office annotations before police loss report, remove damaged-card return, preserve common requirements and receipt-dependent delivery.
- Separate5 fee,10 undertaking face amount,1 stamp and conditional3-year undertaking obligation. No unconditional16 total or fabricated dates/liability; evaluate initial and final amounts.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `stage_changes`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
