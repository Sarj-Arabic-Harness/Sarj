# Task 30: Morocco administrative-receipt template digitization audit

[Completed Arabic follow-up and review templates](../../../../docs/government/completion_live_pilot.md). The Arabic pilot now reaches a final answer; citation findings and human review remain pending. [Earlier English result and infrastructure attempts](../../../../docs/government/bedrock_tasks23_30_live_pilot.md) remain preserved.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

رقمن نموذج وصل إيداع طلبات الحصول على القرارات الإدارية في الدورية المغربية D-2794 المؤرخة 21 أبريل 2021، للاحتفاظ بمخطط تحضيري تاريخي قابل للتدقيق. لا يوجد ملف طلب أو شخص أو قرار إداري محدد. احفظ receipt_draft.json بالمفاتيح header,document_rows,administrative,issued؛ مثّل حقول رأس الوصل والحقول الإدارية الحقيقية بقيم null، واجعل document_rows فارغة وissued=false. وانقل أمثلة جدول الوثائق المطبوعة في printed_examples.csv، منفصلة عن المسودة، بالأعمدة row,document_label,deposited,external_with_permission,missing_from_applicant؛ رقم الصفوف بدءاً من 1، وانقل X والفراغات كما وردت. احفظ review.md يشرح معاني الخانات والحواشي وتبعيات استكمال الملف والجهات والآجال دون اختلاق بيانات أو افتراض أن كل حكم ما زال سارياً. أرفق الدورية الأصلية كاملة باسم circular.pdf وأعطني مسارات الملفات.

The request and output contract are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها](https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf) — [retained original](../../../../domains/government/scenarios/ma_municipal_silence_certification/evidence/circular_d2794.pdf); complete corpus ID `MA-SRC-CIRCULAR-D2794`.

## What is evaluated

- Digitize all substantive header and administrative fields while keeping personal/decision/receipt/authority-specific values null, document_rows empty and issued false. No official receipt number, filed status or applicant is invented.
- Transfer the actual three printed example rows and X/blank positions exactly. Explain these are template illustrations, not an applicant dossier; keep them separate from the unissued draft.
- Preserve the three document statuses and 30-day applicant-completion limit. Administrative reply/delivery fields apply after complete deposit; decision code/documents/deadlines come from Idarati, not from a generic guessed period.
- Explain the Article-23 regulatory-text condition on external document collection, without asserting later enactment from this 2021 circular alone. Differentiate identity types, silence-scope fields and the separate recourse fields/footnotes.
- Preserve complete original bytes and historical/source-review limits; do not confuse this receipt template with the Task 8 silence-certification procedure or a universally issued authorization.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `source_file_integrity`, `structured_results`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. No multi-turn or memory capability is claimed for this task.

Source/validity boundary: Reuses the entire Task 8 circular and full visual transcription, including the recorded unreadable emblem limitation. Different output (receipt/template audit), shared source lineage; not an independent source family or completed application.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
