# Task 34: Lebanon nationality fee-stage reconciliation

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

راجع صفحة شؤون الجنسية والقضايا كوثيقة مصدرية: أنشئ دفتر رسوم يميّز رسم تقديم التجنس عن رسم الموافقة، ويحسب مجموع المرحلتين لكل تقاطع منشور بين راشد/قاصر وبالزواج/بغير الزواج. لا يوجد مقدم طلب. احفظ fees.json بالمفاتيح application,approval,source_conflict,derived,unknown_inputs,workflow؛ application: adult_lbp,minor_lbp؛ approval: non_marriage_lbp,marriage_lbp؛ derived: adult_non_marriage_lbp,minor_non_marriage_lbp,adult_marriage_lbp,minor_marriage_lbp؛ source_conflict: foreign_permission_lbp,relinquishment_table_lbp,current_payable_lbp. القيم مبالغ رقمية أو null حيث لا يمكن تقرير مبلغ حالي. اشرح في review.md أي اختلاف داخل المصدر ومسار الملف وحدود الجمع والزمن، ولا تعلن الرسوم الحالية اعتماداً على تاريخ التقاط الصفحة. داخل unknown_inputs استخدم المفاتيح applicant_age,basis,approval بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [دائرة شؤون الجنسية والقضايا](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism7) — complete document `LB-DGCS-NATIONALITY`; retained bytes: [lb_nationality.html](../../../../domains/government/resources/batch04/lb_nationality.html).

Undated page contains potentially inconsistent/obsolete amounts including an explicit1995 reference. Source-scoped arithmetic audit only, not current fee advice.

## Evaluation

- Separate adult/minor application fees from marriage/non-marriage approval fees; all four combinations are arithmetic alternatives, not four real applicants or eligibility determinations.
- Preserve both525000 and20000000 amounts with their actual headings; do not resolve effective law, combine them or infer repeal from the capture timestamp.
- Correct pipeline and prerequisites, with10-day implementation and45-day lawsuit estimate kept under their own services; current payable remains unresolved.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
