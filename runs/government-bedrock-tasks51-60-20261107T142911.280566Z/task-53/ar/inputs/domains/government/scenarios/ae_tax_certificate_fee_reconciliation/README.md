# Task 53: UAE tax-certificate fees, timing and guide precedence

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

قارن بطاقة خدمة شهادات الموطن الضريبي والأنشطة التجارية مع دليل TPGTR1 المتاح، وأنشئ سجل قرار ورسوم يميز بين شهادة الموطن والأنشطة، وبين فئات مقدمي الطلب والنسخة الإلكترونية والورقية والنموذج الدولي. لا يوجد ملف إقامة أو شركة بعينها. احفظ calculations.csv بأعمدة category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed؛ الصفوف trc_registered,trc_unregistered_natural,trc_unregistered_legal,commercial_activity، وجميع القيم بالدرهم. احفظ result.json بمفاتيح fees,clocks,eligibility_routes,precedence,unknown_inputs. fees يحتوي prepaid_before_submission,refundable_if_rejected,tax_group_discount_supported قيماً منطقية. clocks يحتوي complete_application_workdays,paper_after_payment_workdays,international_form_workdays,international_form_noncompletion_workdays,combined_paper_and_form_workdays أعداداً، مع شرح نقطة بداية كل مدة. precedence سجل للفروق وكيف حسمتها المصادر نفسها. unknown_inputs يحتوي applicant_type,tax_registration,residence_evidence,treaty,actual_due_date بقيم null. وثّق في review.md لماذا لا تعني الرسوم أو المدد ضمان الأهلية أو التسليم. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Compute electronic and one-paper totals for each stated class, preserving the 50 application fee, 250 per printed certificate and corporate-tax registration meaning; VAT registration alone is not the TRC discount rule.
- Resolve the old-guide/payment-timing difference using the card explicit precedence statement; distinguish source publication, capture and effective-law claims.
- Separate the 10/5/10/30-workday clocks, their triggers and the combined international-form case; no automatic sum or calendar deadline.
- Distinguish non-treaty residency routes, treaty-specific evidence and active-VAT commercial certificate; preserve explicit passport requirement and reject group-as-resident shortcut.
- No actual applicant eligibility, treaty outcome or government issuance is established by the fee table.

## Sources and scope

- [إصدار شهادات الموطن الضريبي والأنشطة التجارية](https://tax.gov.ae/ar/services/issuance.of.tax.certificates.aspx) — `AE-FTA-CERTIFICATES`; [retained original](../../../../domains/government/resources/batch06/ae_certificates.html).
- [المقيم الضريبي وشهادة الموطن الضريبي TPGTR1 — مايو 2025](https://tax.gov.ae/Datafolder/Files/Pdf/2025/Tax%20Resident%20and%20TRC%20-%20AR%20-%2018%2005%202025.pdf) — `AE-FTA-TRC-GUIDE`; [retained original](../../../../domains/government/resources/batch06/ae_trc_guide.pdf).

Complete 57-page May2025 guide plus live retained service card; fee paragraphs visually checked. Layout extraction preserves all text but diagrams require originals. Independent legal/source review pending.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
