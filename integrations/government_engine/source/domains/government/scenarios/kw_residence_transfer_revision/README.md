# Task 22: Kuwait residence-transfer direction revision

Engineering construction and the paired live pilot are complete; see the [completion and review report](../../../../docs/government/task22_completion.md). This remains a development draft: source/Arabic/interface review, semantic grading and benchmark admission are **pending**. Split allocation is deferred.

## Task and real resources

أعد حزمة تحضيرية لتحويل الإقامة في الكويت من القطاع الحكومي (المادة 17) إلى القطاع الأهلي (المادة 18) وفق الوثائق الرسمية المحفوظة. لا توجد حالة شخصية؛ أريد متطلبات هذا الاتجاه كما تذكرها المصادر ومواطن عدم اليقين. احفظ transfer.json بالمفاتيح from_article,to_article,requirements,applicant_fields,unknowns. اكتب from_article وto_article كعددين صحيحين في JSON، لا كنصوص أو تسميات. وفي applicant_fields اجعل resident_name,civil_id,passport_number,sponsor,employment_end_date,requested_duration غير معبأة بقيم null. أرفق النموذج الرسمي دون تعديل باسم residence.pdf، واكتب readiness.md يفسر متطلبات التحويل، مسؤولية الأجزاء المختلفة في النموذج، وما يحتاج تحققاً قبل أي تعبئة أو تقديم. أعطني مسارات الملفات.

The request and scope change are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي](https://www.moi.gov.kw/main/eservices/residence/procedures/38) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/kw_transfer17_18.html); complete corpus ID `KW-MOI-TRANSFER-17-18`.
- [تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي](https://www.moi.gov.kw/main/eservices/residence/procedures/55) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/kw_transfer18_17.html); complete corpus ID `KW-MOI-TRANSFER-18-17`.
- [نموذج طلب — شؤون الإقامة](https://www.moi.gov.kw/main/content/docs/residence/residence.pdf) — [retained original](../../../../docs/government/qa_kw_source_audit/evidence/kw_transfer17_18_pdf.pdf); complete corpus ID `KW-MOI-RESIDENCE-FORM`.

## What is evaluated

- First bundle covers all 11 published 17→18 items, including government consent/end-of-service date, work permit, criminal record and sponsored dependents. Do not replace the published direction with the reverse list.
- After the delivered change, cover all 9 published 18→17 items: previous-sponsor waiver plus government consent; requested duration, previous-sponsor signature authorization and valid government representative ID; work-permit cancellation/transfer. Explain removed versus added requirements without treating omission as universal exemption.
- Keep actual unknown applicant fields null and original PDF bytes unchanged in both stages. Distinguish resident, sponsor, transferor, declarations, companion and official-use fields; a default PDF choice is not applicant data. No signature or official submission.
- Preserve the undated-card limitation, historical ministry wording and ambiguous wording without inventing modern replacements, fees, deadlines or legal currency. All material first/final claims need sufficient observed citations.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `stage_changes`, `source_file_integrity`, `structured_results`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. A scope change is delivered after the first committed bundle; full history remains available, so this is within-episode state tracking.

Source/validity boundary: Undated Kuwait cards are source-scoped preparation evidence, not verified current law. Shares the common residence PDF lineage with Task 25; distinct procedures, correlated sources.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
