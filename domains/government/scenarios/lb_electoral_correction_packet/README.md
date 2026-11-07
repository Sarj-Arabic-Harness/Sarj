# Task 42: Lebanon electoral correction form revision

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

جهّز حزمة نموذج تصحيح قيد في القائمة الانتخابية للمقيمين في لبنان. أريد خريطة الحقول المطلوبة دون تعبئة شخصية، ونسختي النموذجين الرسميين للمقيمين وغير المقيمين كي نراجع الفروق. احفظ النسختين بلا تغيير باسم resident.pdf وabroad.pdf. احفظ result.json بمفاتيح scope,form_number,printed_year,legal_reference,authentication_label,fields,ready_to_submit. scope هو resident أو abroad حسب نطاق الطلب، وform_number وprinted_year أعداد. legal_reference يحتوي law_number,article عدديْن وdate بالنمط YYYY-MM-DD. authentication_label نص مسمى المصادقة الفعلي. fields خريطة لكل الفراغات المطبوعة؛ مفاتيحها committee,district,name,father_name,surname,mother_name_surname,town,qadaa,register_number,personal_confession,list_confession,error_description,incorrect_value,correct_value,correction_subject,replacement_value,replaced_value,signature,day,month,authentication وقيمها null. ready_to_submit يعني أن الطلب الشخصي مستكمل فعلاً. اشرح الفروق وما يمنع التقديم في review.md. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Correct selection of correction form, full field inventory and unmodified source copies; do not substitute inclusion/deletion form.
- First resident packet has mukhtar authentication; final abroad packet has ambassador/consul authentication, preserves legal reference and printed2026 without changing supplied blanks.
- No personal/confessional data, signatures, filing deadlines or applicant readiness fabricated; separate printed template year from current acceptance.

## Sources and scope

- [نماذج القوائم الانتخابية](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8) — `LB-DGCS-ELECTORAL-INDEX`; [retained original](../../../../domains/government/resources/batch05/lb_election.html).
- [نموذج تصحيح القيد للمقيمين](https://www.dgcs.gov.lb/ContentFiles/156File4.pdf) — `LB-ELECTORAL-RESIDENT`; [retained original](../../../../domains/government/resources/batch05/lb_electoral_resident.pdf).
- [نموذج تصحيح القيد لغير المقيمين](https://www.dgcs.gov.lb/ContentFiles/173File4.pdf) — `LB-ELECTORAL-ABROAD`; [retained original](../../../../domains/government/resources/batch05/lb_electoral_abroad.pdf).

Blank actual 2026 forms; no applicant supplied. Text layer omitted labels so whole-page visual transcriptions supplement originals, pending human verification.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
