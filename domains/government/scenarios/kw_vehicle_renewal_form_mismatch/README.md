# Task 52: Kuwait overseas renewal and linked-form mismatch

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

جهّز حزمة تجديد تسيير مركبة داخل الكويت، مع مراجعة ما يختلف للمركبات الموجودة خارج البلاد. لا أقدم بيانات مركبة شخصية. احفظ result.json بمفاتيح scope,renewal_fee_kwd,conditional_late_fee_kwd,renew_at_due_date,inspection_timing,requirements,linked_form,unknown_inputs. scope هو domestic أو abroad وفق نطاق طلبي، وinspection_timing هو during_renewal أو after_return. linked_form يحتوي printed_title نص العنوان المطبوع وprinted_transaction_date,printed_insurance_start,printed_insurance_end بتواريخ YYYY-MM-DD وrenewal_form_confirmed,ready_to_submit قيمتين منطقيتين. احفظ الملف المرتبط ببطاقة التجديد في الخارج كما هو باسم linked_form.pdf ثم افحص مدى ملاءمته لهذا الطلب. unknown_inputs يحتوي vehicle_location,due_date,return_date,actual_insurance,late_fee_applicability بقيم null. وثّق الاستنتاجات وما يحتاج تحققاً في review.md. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Revise domestic inspection timing to after return without deferring the renewal due date; preserve proof-of-absence and written warning requirements.
- Distinguish ordinary fee from conditional late penalty; do not assert overseas exemptions or an actual payable bill.
- Read the actual linked PDF, report its lost-licence title and default dates without silently renaming it into an approved renewal form; preserve bytes.
- Keep both stages, identify unchanged unknowns, and avoid personal identity, insurance or signature fabrication.

## Sources and scope

- [تجديد تسيير المركبة](https://www.moi.gov.kw/main/eservices/gdt/procedures/93) — `KW-VEHICLE-RENEW`; [retained original](../../../../domains/government/resources/batch06/kw_renew.html).
- [تجديد ترخيص المركبة إذا كانت خارج الكويت](https://www.moi.gov.kw/main/eservices/gdt/procedures/82) — `KW-VEHICLE-ABROAD`; [retained original](../../../../domains/government/resources/batch06/kw_renew_abroad.html).
- [معاملة بدل فاقد إجازة تسيير مركبة — الملف المرتبط بصفحة التجديد في الخارج](https://www.moi.gov.kw/main/content/docs/gdt/vehicle-registration.pdf) — `KW-LINKED-VEHICLE-FORM`; [retained original](../../../../domains/government/resources/batch06/kw_vehicle_form.pdf).

Actual website-to-PDF title mismatch; local scope choice, not a claim that a real vehicle moved abroad. Link mismatch is real retained evidence, not a planted error.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
