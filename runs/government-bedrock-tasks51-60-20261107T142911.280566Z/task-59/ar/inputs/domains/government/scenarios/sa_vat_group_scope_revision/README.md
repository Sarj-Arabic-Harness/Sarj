# Task 59: Saudi entity-to-VAT-group registration and verification boundaries

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

حضّر حزمة تسجيل منشأة في ضريبة القيمة المضافة في السعودية مع تمييز التسجيل كمجموعة عن تسجيل منشأة، وبيّن كيف نتحقق لاحقاً من التسجيل وفق الخدمة الرسمية. لا أعطي سجلات منشآت أو مبالغ إيراد. احفظ result.json بمفاتيح scope,minimum_group_entities,group_creation_requires_approval,group_effective_month_offset,later_authority_date_possible,requirements,verification,timing_note,unknown_inputs. scope هو entity أو group، والحقول الخاصة بالمجموعة تظل وصفاً مقارناً لقواعدها في الحالتين. verification يحتوي is_registration_action,one_identifier_suffices,available_to_public قيماً منطقية وidentifier_options قائمة. unknown_inputs يحتوي entity_revenues,member_records,relationship_evidence,approval_date,actual_registration_status بقيم null. اكتب review.md بالمستندات ومسؤولية الممثل والأعضاء وتسلسل الموافقة والتحقق وحدود المصادر. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- First prepare entity registration; after revision use group-specific representative/aggregate data, other-member VAT number if any, taxable transactions and linkage proof.
- A group requires at least two resident legal persons subject to statutory conditions; do not infer every pair qualifies or invent unstated ownership percentages/revenue thresholds.
- Distinguish completion notification from approval and approval from group effective date: next-month first day or a later authority-set date, not next day or submission date.
- Verification uses any one of the three published identifiers and is available to taxpayers/public; it does not register, approve or establish an unsupplied group status.
- Keep editorial scope changes and actual missing records separate; produce both committed stages without claiming government action.

## Sources and scope

- [التسجيل في ضريبة القيمة المضافة للمنشآت](https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx) — `SA-VAT-ENTITY`; [retained original](../../../../domains/government/resources/batch06/sa_vat_registration.html).
- [التسجيل في ضريبة القيمة المضافة للمجموعة](https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx) — `SA-VAT-GROUP`; [retained original](../../../../domains/government/resources/batch06/sa_vat_deregistration.html).
- [التحقق من التسجيل في ضريبة القيمة المضافة](https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx) — `SA-VAT-VERIFY`; [retained original](../../../../domains/government/resources/batch06/sa_vat_reg_actual.html).

Three complete service cards; intentionally source-scoped, not a substitute for unsupplied full VAT regulation or company dossier. No threshold figures guessed.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
