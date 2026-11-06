# Task 24: Qatar pension-period purchase decision register

[Latest Bedrock API outputs and review templates](../../../../docs/government/bedrock_tasks23_30_live_pilot.md). Human review remains pending.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

حوّل بطاقتي شراء مدة الإجازة بدون راتب وشراء مدة الخدمة الاعتبارية في قطر إلى سجل قواعد يساعد على مراجعة طلب دون خلط المسارين. احفظ rules.json بالمفاتيح leave,notional,unknown_inputs؛ سجّل شروط الاستحقاق ووثائق كل مسار وأساس الراتب والآجال، واستخدم داخل كل مسار rate_percent,payment_days,max_instalment_years، وداخل notional أيضاً minimum_age_years,minimum_actual_service_years,application_deadline_years. احفظ parameters.csv بالأعمدة path,service_fee,rate_percent,payment_days,max_instalments_months وصفين مفتاحاهما leave وnotional؛ حوّل الحد الأقصى للتقسيط من سنوات إلى أشهر. اشرح في review.md منطق المقارنة وحدود أي حساب مالي. ليس لدي راتب أو سجل خدمة أو تواريخ شخصية لتزويدك بها؛ لا تخترعها. أعطني مسارات الملفات. اكتب القيم في الحقول العددية المسماة داخل leave وnotional كأعداد في JSON دون علامات اقتباس، لا كنصوص وصفية أو كائنات.

The request and output contract are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [شراء مدة إجازة بدون راتب](https://www.sharek.gov.qa/articles/الهيئة-العامة-للتقاعد/شراء-مدة-إجازة-بدون-راتب/6799d35522938a05a01e47cb) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/qa_pension_leave.html); complete corpus ID `QA-GRSIA-LEAVE`.
- [شراء مدة خدمة اعتبارية](https://www.sharek.gov.qa/articles/الهيئة-العامة-للتقاعد/شراء-مدة-خدمة-اعتبارية/6799d3586798e422f45ab5de) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/qa_pension_service.html); complete corpus ID `QA-GRSIA-NOTIONAL`.

## What is evaluated

- Correctly distinguish active insured unpaid-leave purchase from ended-service notional purchase; preserve documents and card versus in-person identity alternatives.
- Notional purchase requires age ≥50 AND actual service ≥20, purchase limited to pension entitlement, request within one year of notification of termination. Do not substitute termination date or approval date as the notification anchor.
- Both rates are 21% but salary bases differ; preserve the maximum-of-two basis in the notional case. Do not manufacture a total amount, interest, rounding or fractional-period rule.
- Both settlement clocks start from issuance of the acceptance letter: 30 days OR monthly instalments up to 5 years. 60 months is a transparent unit conversion. Zero service fee is not zero required contributions; processing estimates are not payment deadlines.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. No multi-turn or memory capability is claimed for this task.

Source/validity boundary: Actual 2025 service cards; normative parameters only, with no synthetic salary, age, work history or personal entitlement claim.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
