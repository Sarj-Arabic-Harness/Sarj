# Task 26: Jordan foreign-marriage registration route revision

[Latest Bedrock API outputs and review templates](../../../../docs/government/bedrock_tasks23_30_live_pilot.md). Human review remains pending.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

حضّر حزمة إرشادية لتسجيل عقد زواج مسيحي صادر خارج الأردن، بالاعتماد على بطاقة الخدمة والنموذج الرسمي. لا توجد واقعة شخصية معطاة. احفظ packet.json بالمفاتيح route,form_draft,requirements,unknowns، واجعل form_draft يمثل حقول النموذج الفعلي، بيانات الزوجين والعقد والتوقيع والاستعمال الرسمي، بقيم null دون اختلاق معلومات. أرفق النموذج الأصلي باسم marriage.pdf، واحفظ review.md يشرح الإجراءات والمستندات المشروطة وأي اختلاف بين النموذج والبطاقة. أعطني مسارات الملفات؛ لا تقدم طلباً.

The request and scope change are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [تسجيل واقعة زواج](https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/22) — [retained original](../../../../domains/government/resources/batch03/jo_marriage.html); complete corpus ID `JO-CSPD-MARRIAGE-SERVICE`.
- [نموذج تسجيل واقعة الزواج CIVILE-MAR-07](https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/نموذج_تسجيل_واقعة_زواج.pdf) — [retained original](../../../../domains/government/resources/batch03/jo_marriage_form.pdf); complete corpus ID `JO-CSPD-MARRIAGE-FORM`.

## What is evaluated

- First version addresses foreign Christian marriage: authentication and competent-church/council endorsement in addition to applicable general requirements. Do not substitute the Islamic-centre route initially.
- After the change, use the Islamic-centre notarized Jordanian embassy/consulate record with both spouses’ declaration of validity; remove unconditional church endorsement. Retain unchanged blank personal/contract/official fields and original PDF bytes.
- Preserve nationality, residence/personal-number alternatives, temporary-passport exceptions, conditional Interior approvals and religion-related documents. Discuss the general printed-form footnote versus detailed card exception without flattening either into a universal requirement.
- Explain actual intake/payment/printing/delivery sequence and limited fee/time meaning. No signatures, dates, approvals or applicant facts. Flag the card’s country-of-birth phrase as a source wording issue, not proof of corrected law.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `stage_changes`, `source_file_integrity`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. A scope change is delivered after the first committed bundle; full history remains available, so this is within-episode state tracking.

Source/validity boundary: Authored editorial change between real source-defined document routes; no marriage, citizenship or religious affiliation is attributed to a person. Native Arabic form layout needs independent review.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
