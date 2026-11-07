# Task 39: Morocco administrative-appeal clock and escalation model

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

أريد نموذجاً إجرائياً تاريخياً للطعن الإداري كما تصفه الدورية المحفوظة، لمسار القرارات التي لا يعتبر السكوت فيها موافقة. احفظ appeal.json بالمفاتيح scope,clocks,anchors,nodes,unknown_dates,operational_status,forbidden_inferences؛ داخل clocks الأعداد initial_appeal_days,president_response_days,invited_resolution_days. اجعل nodes بعناصر id,actor,action,requires,status حيث requires قائمة معرفات وstatus دائماً planned. داخل unknown_dates مفاتيح negative_reply,original_deadline,appeal_received,invitation_received بقيمة null، فلا يوجد طلب أو رد أو تاريخ شخصي. بيّن في review.md اختلاف نقاط بدء الآجال ومتى يكون التصعيد متاحاً وما لا تثبته هذه الدورية عن التشغيل الحالي؛ لا تحولها إلى استشارة لمعاملة قائمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها](https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf) — complete document `MA-SRC-CIRCULAR-D2794`; retained bytes: [circular_d2794.pdf](../../../../domains/government/scenarios/ma_municipal_silence_certification/evidence/circular_d2794.pdf).

Same entire2021 circular/transcription as Tasks8/30, new administrative-appeal outcome. Shared lineage, not independent legal evidence; capture does not establish current implementation.

## Evaluation

- Correct non-silence-approval branch,30-day alternative anchors and competent president; do not equate it to automatic approval or initial processing caps.
- Preserve15-day no-response escalation and wali/governor invitation to president to decide within10 days under actual wording; no automatic substituted decision or fabricated summed deadline.
- Historical implementation caveat, no current-effect claim, no unprovided dates; accept alternate sufficient graph decompositions and explicitly bounded interpretations.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `workflow_graph`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
