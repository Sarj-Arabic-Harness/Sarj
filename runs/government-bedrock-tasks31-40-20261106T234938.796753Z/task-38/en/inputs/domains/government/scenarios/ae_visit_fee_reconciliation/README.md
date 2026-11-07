# Task 38: UAE visit-visa fee and guarantee reconciliation

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

أعد سجل شروط وحسابات لفئة زيارة قريب أو صديق في صفحة إصدار التأشيرة. افصل حدود دخل المضيف المقيم ودرجات القرابة وصلاحية الدخول عن مدد البقاء. احفظ rules.json بالمفاتيح resident_host_thresholds,clocks,fee_parameters,unknown_inputs,boundaries. resident_host_thresholds: first_degree_aed,second_third_degree_aed,friend_aed؛ clocks: entry_validity_days,stay_options_days,maximum_total_stay_days؛ fee_parameters: request_aed,smart_aed,single_per_month_aed,multiple_per_month_aed,single_guarantee_aed,multiple_guarantee_aed,deposit_service_aed. كل القيم أعداد عدا stay_options_days قائمة أعداد. احسب الخيارات single وmultiple لكل من 1 و2 و3 أشهر فوترة في fees.csv بأعمدة mode,months,fees_excluding_guarantee,guarantee,listed_cash_requirement؛ الرسوم تستثني مبلغ الضمان نفسه وتضم رسم إيداعه. اشرح في review.md نطاق الحساب واسترداد الضمان وحدود التمديد دون اختراع واقعة سفر أو طريقة تحويل الأيام لأشهر. داخل unknown_inputs استخدم المفاتيح host_income,relationship,chosen_stay,entry_date بقيم null لعدم تقديم الوقائع اللازمة. رتّب stay_options_days تصاعدياً. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [إصدار تأشيرة — جميع الفئات](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e60) — complete document `AE-ICP-VISA`; retained bytes: [ae_visa.html](../../../../domains/government/resources/batch04/ae_visa.html).

Complete category mappings from HTML. Billing1/2/3 months are authored output choices, not invented travelers or official day/month conversion. Prices source-scoped.

## Evaluation

- Preserve resident-host category and kinship thresholds; avoid importing residence or institutional categories from the full page.
- Separate60-day issue-to-entry validity,30/60/90 stay choices and120 total-stay cap; no automatic extension or inferred180-day visit entitlement.
- All six fee combinations separate refundable-under-conditions guarantee from fee expenses and include deposit-service charge; no unqualified total quote or calendar-month/day equivalence.
- Preserve refund request and exit/cancellation/no-violation conditions, and distinguish private calculations from official assessed fees.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
