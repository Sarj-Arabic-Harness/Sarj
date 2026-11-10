# Task 58: Lebanon foreign death registration and archival-copy routing

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أعد خريطة مسارات لوفاة أجنبي وتحصيل نسخة عن وثيقة منفذة في لبنان. فرّق بين تسجيل وفاة جديدة داخل بيروت أو خارجها، وطلب نسخة من الخارج، وطلب نسخة عبر دائرة الإحصاء والميكروفيلم. لا توجد واقعة وفاة أو هوية أو تاريخ معطى. احفظ result.json بمفاتيح registration,abroad_copy,archive_copy,fee_scope,nodes,unknown_inputs. registration يحتوي beirut_published_days,delay_threshold_days أعداداً وsyrian_or_understudy_passport_substitution قيمة منطقية. archive_copy يحتوي application_stamp_lbp,document_stamp_lbp,one_request_one_copy_stamp_total_lbp,with_number_and_date_minutes أعداداً وwithout_number_and_date_minutes رقماً أو null بحسب المنشور. fee_scope يشرح اختلاف رسوم الصفحتين وحدود تطبيق الأرقام القديمة وعدم خلطها. unknown_inputs يحتوي nationality,event_place,event_date,document_number,execution_date,applicant_authority بقيم null. اكتب review.md بالمرفقات والجهات وقنوات الطلب والمراجعة وحدود المدد. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus="planned". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Separate new registration, abroad copy and archival copy; map Beirut versus outside Beirut and nationality-dependent passport substitution/matching without re-registering an existing event.
- Preserve death attestation/witness/doctor qualification, embassy evidence, execution/matching and foreign-authority forwarding roles.
- For archive preserve referral/authentication, owner or lawful agent, official-mail return, identity alternatives when number/date absent, and conditional15minute estimate.
- Derive200000LBP for one request and one copy only; do not harmonize unrelated historical foreign-event stamp/fine entries into a current universal fee.
- Do not invent personal death data, authority to obtain a record, actual current applicability or an unstated service clock.

## Sources and scope

- [دائرة وقوعات الأجانب](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3) — `LB-DGCS-FOREIGN`; [retained original](../../../../domains/government/resources/batch06/lb_foreign.html).
- [دائرة الإحصاء والميكروفيلم — نسخ الوثائق المنفذة](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism1) — `LB-DGCS-ARCHIVE`; [retained original](../../../../domains/government/resources/batch06/lb_stats.html).

Two actual DGCS departments with distinct procedures and fee scopes. The foreign-event page retains historical fee wording; no unsupported current-law claim or personal death dossier.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
