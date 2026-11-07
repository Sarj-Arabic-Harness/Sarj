# Task 43: Lebanon judicial birth-registration routing

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أعد خطة عمل مرجعية لتنفيذ قرار قضائي بقيد مولود في لبنان وفق صفحة قيود الأحوال الشخصية، وقارنه بقرار تصحيح القيود. استخرج الوثائق وأدوار المراجع ومساري الموافقة والاعتراض والبديل المسموح لإثبات الزواج. لا يوجد قرار قضائي أو مولود بعينه. احفظ result.json بمفاتيح birth,correction,nodes,unknown_inputs. birth يحتوي published_duration_weeks,fee_lbp عدديْن وmarriage_copy_alternative_available قيمة منطقية، وdocuments قائمة. correction يحتوي fee_lbp عدداً وpublished_duration قيمة null إن لم يذكرها المصدر. nodes رسم اعتماد؛ كل عقدة id,actor,action,requires,status حيث requires قائمة معرفات وstatus دائماً planned. unknown_inputs يحتوي judgment,birth_record,parents_record,approval_decision بقيم null. احفظ review.md مع المقارنة وحدود شرط تجاوز السنة، ولا تجعل مساري الموافقة والاعتراض خطوتين واجبتين بالتتابع. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Full four-document birth packet, exact alternative marriage-date evidence, and meaningful contrast to correction evidence.
- Correct court→registrar→district→service→DG dependency order; approval and objection are conditional sibling branches, not both completed or obligatory.
- Limit >one-year note to unregistered birth within Lebanon; no automatic application to foreign-born records. Preserve empty correction duration and distinguish one-week stated service time from court process.

## Sources and scope

- [قيود الأحوال الشخصية](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4) — `LB-DGCS-CIVIL`; [retained original](../../../../domains/government/resources/batch05/lb_civil.html).

Entire DGCS page includes multiple unrelated procedures and potentially dated fees. Scope is published judicial implementation, not obtaining a judgment or present legal advice.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
