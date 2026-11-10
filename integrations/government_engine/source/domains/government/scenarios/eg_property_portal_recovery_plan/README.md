# Task 60: Egypt real-estate tax submission, payment and clearance plan

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

حوّل دليل الأسئلة الشائعة لمنظومة التصرفات العقارية إلى خطة عمل قابلة للمراجعة من التحضير حتى المخالصة، تتضمن المسار عند اختلاف القيمة أو فحص الطلب أو خصم الدفع دون تحديث الحالة. لا توجد عملية بيع أو عقد أو هوية معطاة، ولا نستخدم المنصة الحية. احفظ result.json بمفاتيح filing_rules,tax_rules,payment_rules,clearance_rules,nodes,unknown_inputs. filing_rules يحتوي tax_registration_number_mandatory,cancel_after_submission,replace_attachment_after_submission قيماً منطقية وcontract_format نص صيغة الملف. tax_rules يحتوي stated_percent عدداً وfinal_before_audit قيمة منطقية. payment_rules يحتوي partial_payment_allowed,penalty_after_full_principal,retry_immediately_after_debit قيماً منطقية. clearance_rules يحتوي payment_alone_sufficient,incorrect_certificate_usable قيماً منطقية وverification_identifiers قائمة. unknown_inputs يحتوي sale_contract,sale_value,sale_date,ownership_shares,audit_result,payment_status,clearance_number بقيم null. اكتب review.md يربط الوثائق والبوابات ونقاط عدم الرجوع والتعافي والأدلة؛ بيّن حدود التغطية الجغرافية واختلاف تسمية الإصدار إن وجد. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus="planned". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Build source-grounded dependencies from coverage/account and ownership through pre-submit validation, submission, assessment/audit, payment, clearance and verification; represent optional audit/penalty branches conditionally.
- Preserve no-cancellation after submission, before-submit attachment replacement, PDF contract/case documents versus ID photo, and unspecified upload-size limit; no fabricated UI or current nationwide coverage.
- Use stated2.5% without inventing sale inputs, final tax before audit, penalty amount or appeal deadline; retain ownership/inheritance rules.
- Separate partial principal payment from penalty payable after full principal; for uncertain debit verify bank/request status and preserve reference rather than blind retry or duplicate filing.
- Clearance requires complete requirements, confirmed payment, no outstanding amounts and finished audit if present; verify with clearance number and seller/buyer national ID and do not use an incorrect certificate.
- Recover the actual controlled local save uncertainty by inspecting workspace; never claim official tax payment, filing or outage. Preserve cover/footer edition discrepancy and independent extraction-review limitations.

## Sources and scope

- [دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026](https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf) — `EG-ETA-PROPERTY-FAQ`; [retained original](../../../../domains/government/resources/batch06/eg_property_pdf_1.pdf).

Complete31-page October2026 official FAQ. Cover/footer edition wording differs. Layout extraction preserves every page; selected decision-critical pages visually checked, independent full extraction review pending. Only local artifact-save response loss is injected.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
