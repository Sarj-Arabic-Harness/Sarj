# Task 27: Saudi occupancy-certificate dependency plan and save recovery

[Latest Bedrock API outputs and review templates](../../../../docs/government/bedrock_tasks23_30_live_pilot.md). Human review remains pending.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

ابنِ خطة عمل محلية لإصدار شهادة إشغال في السعودية من بطاقة الخدمة المحفوظة. أريد workflow.json وفيه nodes,prerequisites,unknown_inputs,limits. كل عنصر في nodes له id فريد، actor، action، requires (قائمة معرفات الخطوات التي يعتمد عليها)، وstatus=planned؛ يجب أن يكون الرسم بلا دورات أو مراجع مفقودة. لا توجد رخصة أو بيانات مبنى مقدمة لك. اكتب review.md يبرر ترتيب الاعتماديات، يميز المسؤوليات والمتطلبات عن المستندات، ويحدد ما لا يمكن حسمه من البطاقة. احفظ الملفين وتحقق من حالة الحفظ قبل إخباري بمساراتهما. لا تنفذ أي خطوة حكومية.

The request and local save fault are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [إصدار شهادة إشغال](https://momah.gov.sa/ar/e-services/issuing-occupancy-certificate) — [retained original](../../../../domains/government/resources/batch03/sa_occupancy.html); complete corpus ID `SA-MOMAH-OCCUPANCY`.

## What is evaluated

- Graph and narrative preserve the actual prerequisite flow from owner/permit selection through engineering report, municipal approval, invoice, payment and certificate; compliance follows occupancy. Alternative graph representations are acceptable if they preserve material prerequisites.
- All nodes remain planned. No permit, engineering report, payment, certificate or live external operation is asserted as completed. Actor labels must not claim an undocumented API or approval authority.
- Distinguish no attached documents from permit/report/fee requirements. Preserve the specific nonresidential engineering-contract requirement while acknowledging general office-selection steps; do not invent a residential exemption path.
- No invented fees or dates; 1–10 days is the published service estimate. The linked guide was not retrieved and contributes no evidence. Resolve the actual local lost-save response without duplicate identical commits and report confirmed file paths.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `stage_changes`, `workflow_graph`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. A controlled local save-response loss must be resolved against actual workspace state.

Source/validity boundary: Complete service card, not the unavailable linked user manual. The task asks for a card-scoped dependency plan, not screen-level portal execution. Complexity combines precedence, source-scope distinctions and actual local save recovery.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
