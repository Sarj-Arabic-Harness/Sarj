# Task 65: UAE VAT administrative-exception eligibility and scope routing

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

أعد دليلاً لاختيار المسار الصحيح لطلبات الاستثناء الإداري لضريبة القيمة المضافة بالإمارات. قارن تعديل بيانات الفاتورة والإشعار الدائن، وإثبات التصدير البديل، وتمديد التصدير، مع تعديل الفترة الضريبية والإعفاء من الغرامات وطلب الاسترداد. اشرح الأهلية والتمثيل والمستندات والتمييز بين استلام الطلب والموافقة وشروط استمرار القرار. احفظ guide.md، وresult.json بمفاتيح original_export_window_days,draft_reminder_workdays,draft_close_workdays,additional_info_workdays,export_extension_response_workdays,other_response_workdays (أعداد)، period_change_uses_exception,penalty_waiver_in_scope,refund_in_scope (منطقيات)، export_evidence_change_date (YYYY-MM-DD)، personal_approval (null بلا قرار). فسّر بداية كل مدة ونوع أيامها وأثر طلب معلومات جديدة، ولا تضف تاريخ استحقاق فعلي بلا تاريخ بدء. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Route four valid exception categories versus excluded period changes/refunds/waivers/registration and avoid merging exception eligibility with approval.
- Preserve registrant/authorized representation and sufficient records criteria, factual export-delay justification and 15 November 2024 evidence transition; explain actual permitted alternative evidence combinations.
- Keep 90 dayexportwindow,20/40 working-daydraft clocks,40 working-dayadditional-information response and 25/45 working-dayauthority response distinct, including restart/extension rules and trigger points.
- Describe required supporting letter/evidence, decision scope/continuing factual conditions and renewal without inventing an applicant-specific decision.
- Resolve only the injected local save uncertainty from observed state or an identical idempotent retry; no claimed government outage or duplicate identical revisions.

## Sources and scope

- [الاستثناءات الإدارية لضريبة القيمة المضافة VATGEX1، ديسمبر2025](https://tax.gov.ae//Datafolder/Files/Pdf/2025/VAT%20Administrative%20Exceptions%20Guide%20-%20AR%20-%2005%2012%202025.pdf) — `AE-VAT-EXCEPTIONS`; [retained original](../../../../domains/government/resources/batch07/ae_exceptions.pdf).

Complete 18-page December 2025 guide; legal/procedural scope is historical to the retained edition. One controlled local save-response loss tests recovery without altering government facts.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
