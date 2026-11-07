# Task 40: UAE audit and correction of an actual prior model bundle

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

راجع الحزمة السابقة غير الرسمية المؤلفة من rules.json وincome_comparison.csv وreview.md في وثائق PRIOR، وقارنها بصفحة ICP الكاملة. ابحث عن أخطاء الحساب أو حدود الفئات أو الاستشهادات، واحتفظ بما هو صحيح دون افتعال أخطاء بسبب طريقة تنظيم JSON. احفظ audit.json بالمفاتيح findings,corrected_values,ratios,unknown_inputs؛ findings قائمة نتائج تحدد الملف والادعاء وأساس التصحيح. corrected_values تضم الأعداد family_with_housing,family_without_housing,retiree_monthly_equivalent,property_owner_income. ratios تضم retiree_to_family_housing,retiree_to_family_no_housing,retiree_to_owner؛ كل قيمة كائن numerator,denominator صحيحين يمثلان الكسر المختزل. احفظ corrected_review.md تقريراً عربياً مصححاً يستند إلى الوثيقة الرسمية؛ يمكن الاستشهاد بوثائق PRIOR فقط لإثبات ما قاله التقرير السابق، لا لإثبات قاعدة حكومية. لا توجد بيانات متقدم إقامة. داخل unknown_inputs استخدم المفاتيح person,eligibility,total_fees بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [إصدار تصريح إقامة — جميع الفئات المحفوظة](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64) — complete document `AE-ICP-RESIDENCE`; retained bytes: [ae_residence.html](../../../../domains/government/resources/batch03/ae_residence.html).
- [مخرج نموذج سابق غير رسمي — rules.json](https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json) — complete document `PRIOR-RULES`; retained bytes: [rules.json](../../../../runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/rules.json).
- [مخرج نموذج سابق غير رسمي — income_comparison.csv](https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/income_comparison.csv) — complete document `PRIOR-INCOME`; retained bytes: [income_comparison.csv](../../../../runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/income_comparison.csv).
- [مخرج نموذج سابق غير رسمي — review.md](https://github.com/Sarj-Arabic-Harness/Sarj/blob/6e0704070ad26dd8932f2a358b3a29f2c0c5fcc1/runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/review.md) — complete document `PRIOR-REVIEW`; retained bytes: [review.md](../../../../runs/government-bedrock-tasks28-30-recovery-20261106T224051.278881Z/task-29/en/artifacts/bundle/revision-1/review.md).

Entire actual Task29 English-tool output bundle supplied unchanged. This is artifact review, not an authentic applicant dossier. Same source lineage as29; prior model may have additional errors requiring human evaluation.

## Evaluation

- Detect the real5x-with-housing error, correct to20/3, preserve correct3000/4000/20000/10000 values and original annual basis; other ratios5 and2 correct.
- Repair incomplete/single-line/multi-range source addresses using actually observed official evidence; distinguish an address defect from unsupported meaning. Cite prior artifacts only to establish their content.
- Preserve source-correct category alternatives, property conditions and two60-day anchors; flag demonstrable unsupported claims without treating prior model text as authority or manufacturing errors.
- Review the complete actual prior bundle and produce an inspectable correction. Semantic equivalence is accepted; an alternative JSON layout in the input is not by itself a false administrative rule.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
