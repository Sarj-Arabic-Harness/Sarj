# Task 32: Qatar company closure to branch-only revision

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

أعد حزمة إجراءات لإغلاق شركة ذات مسؤولية محدودة وشطب سجلها وفق الدليل المحفوظ، مع الفصل بين وضعها تحت التصفية، إتمام التصفية والشطب، وإلغاء الرخصة التجارية. احفظ closure.json بالمفاتيح scope,liquidation_required,unknown_inputs,steps,conditions,commercial_license_cancellation؛ scope نص whole_company أو branch_only وliquidation_required قيمة منطقية. اجعل unknown_inputs كائناً يحتوي company_id,partners,liquidator بقيمة null لعدم توافر بيانات. اكتب review.md بالأسباب والشروط والوثائق والحدود. لا توجد شركة فعلية أو هويات أو قرارات شركاء مقدمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [دليل إجراءات وزارة التجارة والصناعة](https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf) — complete document `QA-MOCI-PROCEDURES`; retained bytes: [commerce_procedures_manual.pdf](../../../../docs/government/qa_school_qualification/evidence/commerce_procedures_manual.pdf).

Entire 56-page guide marked April2023, URL path2026 not a legal date. Shares Task23 source family but different procedure/outcome. Three complete-page visual transcriptions reviewed by assistant, independent review pending.

## Evaluation

- Initial output separates entry into liquidation, completion/final accounts, registry deletion and license cancellation; preserves liquidator representative/identity and minor-partner conditional safeguards.
- Final branch-only output removes full-company liquidation and final-account requirements without extending sole-establishment exceptions to an LLC; retains appropriate branch decisions and activity approvals.
- No company facts, votes, authority decisions or government execution invented; preserve unknown_inputs across revisions.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `stage_changes`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
