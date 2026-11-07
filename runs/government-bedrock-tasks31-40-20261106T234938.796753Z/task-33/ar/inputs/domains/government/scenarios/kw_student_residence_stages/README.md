# Task 33: Kuwait student-entry and residence lifecycle

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

حوّل بطاقات سمة الدخول للدراسة والإقامة الأولى والتجديد إلى حزمة مراحل، تبيّن المستندات التي تنتقل بين المراحل والتي لا يصح نقلها تلقائياً. احفظ lifecycle.json بالمفاتيح entry,first,renewal,unknown_inputs,nodes. داخل entry اكتب العدد passport_validity_years؛ داخل first اكتب العددين foreign_record_validity_months,photos وداخل renewal العدد photos. nodes رسم اعتماد للمراحل بعناصر id,actor,action,requires,status؛ requires قائمة معرفات سابقة وstatus دائماً planned لأننا نخطط فقط. اشرح صلاحية المستندات واختلاف جهة التوقيع في review.md. لا يوجد طالب أو قبول أو تواريخ مقدمة. داخل unknown_inputs استخدم المفاتيح admission,passport,entry_date,requested_duration بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [سمة دخول للدراسة](https://www.moi.gov.kw/main/eservices/residence/procedures/31) — complete document `KW-MOI-STUDY-ENTRY`; retained bytes: [kw_study_entry.html](../../../../domains/government/resources/batch04/kw_study_entry.html).
- [الإقامة للدراسة أول مرة](https://www.moi.gov.kw/main/eservices/residence/procedures/116) — complete document `KW-MOI-STUDY-FIRST`; retained bytes: [kw_study_first.html](../../../../domains/government/resources/batch04/kw_study_first.html).
- [تجديد الإقامة للدراسة](https://www.moi.gov.kw/main/eservices/residence/procedures/117) — complete document `KW-MOI-STUDY-RENEW`; retained bytes: [kw_study_renew.html](../../../../domains/government/resources/batch04/kw_study_renew.html).

Undated MOI cards; first issue and renewal wording require currentness review. Shared authority lineage with22/25; student lifecycle has a distinct procedure.

## Evaluation

- Correctly link admission/entry to actually used original visa for first residence without implying visa approval equals residence.
- Distinguish two-year entry-passport requirement, three-month foreign-record validity anchored at issue, two photographs and different signature/education-authority terms; do not silently normalize government/private wording.
- Renewal preserves its shorter list without copying first-issue health/criminal/entry requirements. Graph and review keep administrative events planned and personal dates/fees unknown.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `workflow_graph`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
