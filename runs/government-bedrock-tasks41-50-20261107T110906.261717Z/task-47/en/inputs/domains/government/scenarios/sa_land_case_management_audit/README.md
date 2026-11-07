# Task 47: Saudi land-fee objection and extension scope audit

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أعد دليلاً عملياً للمعلومات التي تثبتها بطاقتا إدارة الاعتراضات وإدارة المدد الإضافية للأراضي البيضاء. نريد تحديد خطوات استعراض ملف قائم والتمييز بينها وبين إنشاء طلب جديد أو صدور قرار فيه. احفظ result.json بمفاتيح objection,extension,contradictions,follow_up,unknown_inputs. objection يحتوي existing_case_required,active_account_required قيماً منطقية وfiling_deadline_days,decision_deadline_days أعداداً أو null إذا لم يرد حد. extension يحتوي existing_case_required,active_account_required قيماً منطقية وallowed_extension_days,decision_deadline_days أعداداً أو null. contradictions قائمة بالفروق داخل البطاقات، وfollow_up قائمة الاستفسارات الدقيقة قبل بناء دليل تقديم كامل. unknown_inputs يحتوي case_id,land,fee_decision,progress_report بقيم null. اكتب review.md يحفظ الخطوات المدعومة والجمهور المستهدف والقيود الزمنية دون تحويل وصف عام إلى إجراء غير موثق. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Retain both useful authenticated existing-case workflows and eligible actor classes; distinguish them from unprovided first-filing procedures.
- Explicitly reconcile broad submit/upload descriptions with existing-case/no-document statements, without falsely resolving them.
- No invented appeal/decision/extension day counts, waiver, automatic approval or instant substantive resolution. Link titles do not establish unseen manuals. Actionable follow-ups identify exact missing evidence.

## Sources and scope

- [إدارة الاعتراضات](https://momah.gov.sa/ar/e-services/adart-alatradat) — `SA-MOMAH-OBJECTIONS`; [retained original](../../../../domains/government/resources/batch04/sa_objections.html).
- [إدارة المدد الإضافية](https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt) — `SA-MOMAH-EXTENSIONS`; [retained original](../../../../domains/government/resources/batch04/sa_extensions.html).

Full successful Nov6 official cards reused unchanged; newly retrieved objection PDF is qualification-only pending screenshot transcription. Tests service-scope audit, not legal appeal merits or authenticated portal execution.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
