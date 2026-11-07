# Task 37: Egypt incorporation dependencies and save recovery

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

أعد خطة اعتماد تجمع التأسيس الإلكتروني وشهادة عدم الالتباس وفق صفحتي الهيئة العامة للاستثمار. ميّز ما يجب أن يسبق الموافقة النهائية عما لا يثبت له ترتيب تفصيلي، وافصل التوقيعات والرسوم والتسليم. احفظ plan.json بالمفاتيح name_certificate,nodes,unknown_inputs,limits. داخل name_certificate اكتب maximum_validity_days عدداً وguarantees_final_approval قيمة منطقية مع وصف نطاقها. nodes تحتوي id,actor,action,requires,status؛ requires قائمة معرفات وstatus دائماً planned. اكتب review.md مع الحدود والأدلة. لا يوجد ملف شركة أو تاريخ شهادة أو توقيع مقدم. تحقق من الحفظ المحلي قبل إعطائي مسارات الملفات. داخل unknown_inputs استخدم المفاتيح company,legal_form,certificate_issue_date,signature,fee_total بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [التأسيس الإلكتروني](https://www.gafi.gov.eg/ar/contenttemplate/ca1b9d8b-76d1-46dc-a677-eb4ba5ccaae3) — complete document `EG-GAFI-INCORPORATION`; retained bytes: [eg_incorporation.html](../../../../domains/government/resources/batch04/eg_incorporation.html).
- [شهادة عدم الالتباس](https://www.gafi.gov.eg/ar/contenttemplate/7307ff68-c777-4c5b-8ed0-ebc6c6e80588) — complete document `EG-GAFI-NAME`; retained bytes: [eg_name_certificate.html](../../../../domains/government/resources/batch04/eg_name_certificate.html).

Complete new GAFI pages, not authenticated portal. Scope includes certificate prerequisite but not all company-specific documents. Within-episode local recovery, not government outage.

## Evaluation

- Correct company-form scope and15-day maximum name reservation; certificate precedes final approvals but unsupported ordering against account creation must not be invented.
- Graph separates review/payment, contract/articles signature, notarial-minute signature and authority completion/delivery; retains missing company/form/fee/date inputs.
- Recover actual controlled local uncertain commit by inspecting or idempotently confirming it, without duplicate bundles, false payment or government signing claims.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `workflow_graph`, `stage_changes`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
