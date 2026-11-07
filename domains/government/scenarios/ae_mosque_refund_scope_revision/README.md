# Task 54: UAE mosque construction-to-operation refund revision

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

حضّر متطلبات استرداد ضريبة المدخلات لبناء مسجد، مع الفصل بين مستندات البداية ومستندات جهة التحقق. لا توجد فواتير أو بيانات متبرع أو مشغل معطاة. احفظ result.json بمفاتيح scope,service_fee_aed,authority_workdays,verification_workdays,payment_target_after_approval_workdays,top_invoice_copies,commercial_annex_expenses_eligible,requirements,clock_note,source_conflicts,unknown_inputs. scope إما construction أو operation؛ المدد أيام عمل والأعداد null إذا لم تثبت للفرع المختار، وcommercial_annex_expenses_eligible قيمة منطقية أو null إذا لم يقررها نص الفرع. unknown_inputs يحتوي mosque_identity,applicant_status,permit,invoices,bank_account,approval_date بقيم null. اكتب review.md يوضح تسلسل الطلب وشروط التأهل، فرق مهلة معالجة الطلب عن وصول المال، وأي تعارض في تعليمات البطاقة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- First-stage construction: distinguish initial documents from verification-stage files, alternative ID by residence, donor eligibility and handover/operation alternatives.
- After revision use operating-period authorization, mosque registration, all-invoice Excel inventory and highest-five invoice evidence; do not impose construction-only attachments.
- Separate construction3/15, operating25 and postapproval5 workday clocks, operating reset after resubmission and bank-dependent receipt.
- Exclude commercial-annex operating expenses, keep one mosque per claim and distinguish free service from the refund amount.
- Flag the construction-step wording inconsistency without guessing an official correction; no actual eligibility, invoices, application or approval is supplied.

## Sources and scope

- [استرداد ضريبة المدخلات المتكبدة عن بناء المساجد وتشغيلها](https://tax.gov.ae/ar/services/refund.mosque.aspx) — `AE-FTA-MOSQUE`; [retained original](../../../../domains/government/resources/batch06/ae_mosque.html).

Single complete card contains separate legal branches and an actual wording inconsistency; scope change is an authored editorial choice. No actual invoices supplied.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
