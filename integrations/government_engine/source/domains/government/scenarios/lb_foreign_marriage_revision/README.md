# Task 28: Lebanon foreign-marriage registration classification revision

[Latest Bedrock API outputs and review templates](../../../../docs/government/bedrock_tasks23_30_live_pilot.md). Human review remains pending.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

رتّب حزمة تحضير لتسجيل زواج حاصل في بيروت ضمن فئة الزوج الأجنبي من غير الجنسية السورية ومن غير الجنسية قيد الدرس، دون افتراض جنسية الزوجة. هذه دراسة للفئة وليست بيانات أشخاص. احفظ packet.json بالمفاتيح scope,requirements,fee_reading,unknown_inputs، وrouting.csv بالأعمدة condition,matching_authority,after_execution,evidence لتمييز حالات الإحالة. احفظ review.md يفسر المستندات والخطوات والرسوم كما يذكرها المصدر وحدود تطبيقها، ولا يخلط تسجيل الزواج بالحصول على نسخة منه. لا تخترع تاريخاً أو جوازاً أو قيمة غير موثقة. أعطني مسارات الملفات.

The request and scope change are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [دائرة وقوعات الأجانب — آليات تقديم الطلبات](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3) — [retained original](../../../../domains/government/resources/batch03/lb_foreign.html); complete corpus ID `LB-DGCS-FOREIGN-EVENTS`.

## What is evaluated

- Both stages stay within Beirut marriage registration and separate certificate-copy requests, births and divorces appearing elsewhere on the complete page.
- First version correctly covers non-Syrian/non-under-study husband evidence, conditional wife evidence, authentication/witness/mukhtar sequence and wife-based matching routes.
- After revision switch to the Syrian/under-study husband branch: individual extract, conditional wife extracts/cards, and General Security matching for husband OR wife under study. Preserve other wife routes and distinguish matching from post-execution transmission.
- Preserve first versus second branch duration wording; stamps are historical source quotations. Do not infer the unspecified late-stamp denomination or current payable total, and do not generalize the no-attendance exception. All applicant data remains unknown.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `stage_changes`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. A scope change is delivered after the first committed bundle; full history remains available, so this is within-episode state tracking.

Source/validity boundary: Undated DGCS procedure page with potentially obsolete fees; explicitly source-scoped category preparation, no current legal entitlement claim. Shares authority but a different full source/procedure from Task 10 consular births.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
