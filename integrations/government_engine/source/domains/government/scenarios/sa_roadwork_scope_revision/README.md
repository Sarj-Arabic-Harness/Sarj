# Task 35: Saudi infrastructure permit scope revision

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

أعد خطة تحضير تصريح أعمال طرق وفق البطاقة المتاحة. احفظ workflow.json بالمفاتيح scope,work_types,unknown_inputs,nodes,conditional_traffic_plan,fee_amount,protection_after_closure؛ scope نص roads أو sidewalks؛ fee_amount عدد أو null؛ unknown_inputs كائن يحتوي project,dates,team,road_closure وكلها null لعدم توفرها. nodes رسم اعتماد بعناصر id,actor,action,requires,status؛ requires قائمة معرفات عقد وstatus دائماً planned. وضّح متطلبات الفريق والمخططات والشروط التابعة لنوع العمل في review.md. لا يوجد مشروع أو فريق أو قرار إغلاق شارع مقدم. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [طلب إصدار تصريح أعمال طرق](https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq) — complete document `SA-MOMAH-ROADS`; retained bytes: [sa_roadwork.html](../../../../domains/government/resources/batch04/sa_roadwork.html).
- [طلب إصدار تصريح أعمال أرصفة](https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft) — complete document `SA-MOMAH-SIDEWALKS`; retained bytes: [sa_pavement.html](../../../../domains/government/resources/batch04/sa_pavement.html).

Complete service cards only. Linked detailed manual/conditions not qualified; no portal-screen, detailed penalty schedule or live permitting claim.

## Evaluation

- Initial plan covers roads creation/maintenance, bounded road-protection-after-closure rule, and complete representative/team/geographic/safety prerequisites.
- Final plan changes to all four sidewalk categories while retaining shared valid prerequisites; no invented numeric protection period or unsupported transfer of road-only effects.
- Source-correct dependency order and conditional traffic plan; no known project, valid license, payment or permit falsely asserted. Unknown inputs preserved.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `workflow_graph`, `stage_changes`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
