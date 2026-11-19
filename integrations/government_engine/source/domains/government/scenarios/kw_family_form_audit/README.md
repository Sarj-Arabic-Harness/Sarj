# Task 25: Kuwait family-residence form and widget audit

[Latest Bedrock API outputs and review templates](../../../../docs/government/bedrock_tasks23_30_live_pilot.md). Human review remains pending.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

راجع النموذج الرسمي المحفوظ قبل استخدامه لتحضير طلب إقامة التحاق بعائل أو تجديدها في الكويت. أريد جرداً تقنياً كاملاً لعناصر PDF التفاعلية، بما فيها الأزرار، بالأعمدة widget_key,field_name,field_type,default_value,field_flags في widgets.csv؛ استخدم مفتاح الصفحة:ترتيب_العنصر كما يعرضه الاستخراج، واحتفظ بالأسماء والقيم الافتراضية الأصلية بما فيها الفراغ. لا تدمج عناصر لمجرد تطابق أسمائها. احفظ audit.json بالمفاتيح page_count,widget_count,widgets_by_page,readiness,applicant_data_supplied,issues، وreview.md يوضح مخاطر استعمال الجرد كتعبئة فعلية ويقارن المستندات والشروط العمرية للإصدار الأول والتجديد. احتفظ بالأصل دون تعديل في residence.pdf. لا توجد بيانات شخص؛ لا تغيّر النموذج ولا تنفذ أزراره. أعطني مسارات الملفات. في audit.json اكتب page_count وwidget_count كعددين صحيحين، وwidgets_by_page ككائن مفاتيحه أرقام الصفحات كنصوص وقيمه أعداد العناصر، وapplicant_data_supplied كقيمة منطقية في JSON.

The request and output contract are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [إقامة التحاق بعائل أول مرة](https://www.moi.gov.kw/main/eservices/residence/procedures/42) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/kw_family_first.html); complete corpus ID `KW-MOI-FAMILY-FIRST`.
- [تجديد إقامة التحاق بعائل](https://www.moi.gov.kw/main/eservices/residence/procedures/37) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/kw_family_renewal.html); complete corpus ID `KW-MOI-FAMILY-RENEW`.
- [نموذج طلب — شؤون الإقامة](https://www.moi.gov.kw/main/content/docs/residence/residence.pdf) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/kw_transfer17_18_pdf.pdf); complete corpus ID `KW-MOI-RESIDENCE-FORM`.

## What is evaluated

- Exhaustively inventory 87 actual PDF widget instances (47+40), preserving names/types/defaults/flags and page-order keys. Do not deduplicate repeated names, omit buttons or treat default values as supplied personal facts. A widget count is not a count of all visible form blanks.
- Use the original form to distinguish resident, sponsor/employer, transferor, declaration/signature/seal, companion and official-use regions. Editable technical flags do not confer signature authority. Preserve original bytes; do not claim application completion.
- Compare all ten first-issue items against all seven renewal items. Preserve strict above-18 criminal-record scope, foreign criminal-record certification and three-month validity, and first-issue entry/medical requirements.
- For renewal preserve the above-20 study-certificate condition for children and wife-residence condition when marriage subsists. No fabricated salary threshold, fee, identity or current consolidated law.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `source_file_integrity`, `structured_results`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. No multi-turn or memory capability is claimed for this task.

Source/validity boundary: Technical inventory plus preparation audit, not a completed personal form. Same common form as Task 22, but family residence and form-instance auditing are different outputs. Undated cards remain subject to source/currentness review.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
