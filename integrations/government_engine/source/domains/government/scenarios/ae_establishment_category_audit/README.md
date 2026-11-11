# Task 44: UAE establishment-card category and guarantee audit

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

ابنِ مقارنة قابلة للتدقيق لإصدار بطاقة منشأة بين الجهات الحكومية والقطاع الخاص وشركات المناطق الحرة. استخرج اشتراطات كل فئة ووثائقها، وافصل الرسوم السنوية والاشتراك والضمانات والغرامات. احفظ result.json بمفاتيح categories,penalties,unknown_inputs. categories كائن بمفتاحي government,private؛ لكل فئة application_fee_aed,annual_issue_fee_aed,smart_fee_aed,system_subscription_aed أعداد وrequirements,documents قائمتان. أضف داخل private tourism_guarantee_aed,system_guarantee_aed,guarantee_deposit_fee_aed أعداداً. penalties يحتوي noncompliance_aed,inactive_establishment_visas_aed,smart_services_misuse_aed أعداداً. unknown_inputs يحتوي applicant_category,years,tourism_status,local_emirate_requirements,payable_total بقيم null. اكتب review.md يوضح أي مبالغ لا يجوز جمعها في فاتورة عامة ولماذا، وبيّن مسار المنطقة الحرة وشروط المخولين بالتوقيع. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Map complete requirements/documents to actual HTML categories, preserving local-emirate/partnership/LLC and free-zone conditions.
- Separate annual issuance, application, smart service and subscription fees from tourism/system guarantees, deposit fee and violation penalties; no universal payable bill.
- Government decree/board/letter requirements differ from commercial licence and authorized ID/unified-number prerequisites; capture not effective date or actual approval.

## Sources and scope

- [إصدار بطاقة منشأة](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d) — `AE-ICP-ESTABLISHMENT`; [retained original](../../../../domains/government/resources/batch05/ae_establishment.html).

Complete source plus mechanically retained category associations. Source lists monetary components without a fully specified applicant bill; no personal or establishment facts supplied.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
