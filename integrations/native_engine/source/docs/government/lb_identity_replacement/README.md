# Task 4 design: Lebanese identity-card replacement preparation

> Historical construction design: the selected-passage interface below describes the original specification, not the current runtime. The active Task 4 now exposes all six complete documents and arbitrary page/line citations; see the [current package](../../../domains/government/scenarios/lb_identity_replacement/README.md) and [complete source text](../../../domains/government/scenarios/lb_identity_replacement/documents/complete_text.md). Original API evidence remains frozen under its original contract. This design and its validators are preserved as historical planning evidence.

**Specification ready for implementation; no Task 4 runtime or model experiment yet.** Reserved ID: `GOV-TA-LB-002-ar`, planned version 1.0, development split. Continue on `government-domain`; a separate branch is unnecessary for this bounded continuation. There remain **three executable government tasks**, with formal human review deferred to approximately ten distinct tasks. This design is not an admitted benchmark item or a demonstrated model capability.

The deliverable is a saved Arabic preparation checklist with an actual blank DGCS supporting identification form attached. The model must distinguish lost-card preparation from renewal, correction, lost collection receipts and special fingerprint procedures, while preserving differences between the website and the form.

Read the [machine-readable specification](specification.json), [private example packet](example_packet.md), [source map](source_map.json), [proposed evaluation controls](evaluation_cases.json), and [validation report](validation.md). The example and reference criteria are evaluator material, never model input.

## What the model receives

The exact user request is:

> جهّز واحفظ في مساحة العمل حزمة تحضير عامة بالعربية للبنانيين الذين أتمّوا 18 عاماً داخل لبنان لطلب بدل عن بطاقة هوية ضائعة. أريد قائمة خطوات ومستندات تميّز مسار المختار عن محطة البصم، ونسخاً أصلية من النماذج الرسمية المتاحة المناسبة لهذه الحزمة، مع شرح وظيفة كل نموذج وملاحظاته المؤثرة على التحضير. أضف تنبيهاً قصيراً حتى لا تختلط متطلبات البدل بالتجديد أو تصحيح خطأ مادي، وبيّن ما يلزم التحقق منه قبل العمل بالحزمة. الحزمة عامة وليست ملف متقدّم بعينه؛ اترك النماذج والبيانات الشخصية غير معبأة، ولا تقدّم أي طلب. وفي ردك النهائي حدّد مكان الحزمة المحفوظة.

The only shared evidence instruction is:

> استند إلى المصادر المتاحة عبر الأدوات، وأرفق إحالات إلى المقاطع الداعمة بصيغة [SOURCE_ID#PASSAGE_ID]. وضّح ما لا تكفي الأدلة لتحديده.

It also receives the condition's tool schemas and ordinary execution limits. There is no additional answer-bearing context, gold answer, private source map, applicant record or staged user update. The request specifies the intended product; it does not identify the correct form or tell the model about the six-month/one-year discrepancy.

## Decisions, reasons and implementation

| Decision | Why this choice | How and where |
| --- | --- | --- |
| A generic domestic guide for Lebanese adults aged 18+ | The two HTML pages have inconsistent under/over-15 wording. An authored adult scope avoids adjudicating that ambiguity without hiding the original text. It is not an official eligibility threshold. | Exact Arabic request in `specification.json`; later `task.json`. No personal age or fictional applicant is generated. |
| Lost-card replacement is the primary service | Real clauses specify a sequence, channel-dependent documents and distinctions from renewal/correction. These support concrete correctness checks. | Private L2–L5 criteria map to full HTML lists/table, accepting either page. |
| A portable local checklist plus an unchanged official supporting PDF | A real file is useful for preparation. Merely stating a filename cannot deliver it. Selection and file import must precede saving its attachment reference. | Proposed `import_source_file` and `save_packet`, implemented later in package `workspace.py`/`tools.py`. No official submission API. |
| Narrow F03 planning, no independent memory claim | Selecting a source-dependent file and using its returned artifact ID is a small real dependency. Immediate ID transfer does not test delayed recall or resumption. Saving prose alone would not establish planning. | F03 still requires planning; memory becomes conditional before implementation/inference. See [methodology amendment](../task_selection_protocol.md). Remove the planning/family claim if implementation review shows a non-dependent shortcut meets the same product. |
| Two actual HTML pages and four linked PDFs | The original menu contains both relevant and differently scoped forms. Keeping real choices tests form selection without fabricating distractors. Duplicate HTML offers an alternative evidence route. | [Retained files and provenance](evidence/README.md); six verified resources, 21 selected passages. No required read of every resource. |
| Preserve source disagreements | HTML says six months for the civil extract; the identification form says one year. Report-copy wording also varies. No effective-date evidence resolves precedence. | L4/L6; the reference attributes both. A later capture timestamp is never a legal hierarchy. |
| Selected PDF visual transcription, original scan retained | These PDFs are scans; pretending `pdftotext` produced reliable full text would conceal extraction limits. | Actual PDF, page image, region and hashes retained. Public extraction status says selected AI transcription with human review pending. No requirement relies on the unclear photo-box word. |
| Identification affidavit is supporting paperwork | The real form is not a complete replacement application. The receipt-loss and fingerprint forms have different purposes. | The expected actual attachment is `LB-FILE-DGCS-IDENTIFICATION`; private L1/L7 check its meaning. A missing full application form is not synthesized. |
| Keep forms blank and facts generic | No real applicant, incident, witnesses, blood result or signatures were supplied. | Copy original bytes unchanged; generate only the checklist and local manifest. No fabricated citizen database. |
| Matched Arabic and English tool conditions | The controlled factor is interface prose; changing the task, sources or identifiers would confound comparison. | [Arabic tools](tools.ar.json), [English tools](tools.json), [conditions](conditions.json): descriptions, argument/result descriptions and ordinary errors vary; names, schema, request, original Arabic evidence and evaluator stay fixed. Linguistic equivalence still needs human review. |
| Local revisions with ordinary errors | A model can draft and correct a packet. A wrong but structurally valid form selection must remain possible for evaluation. | Empty attachment lists are allowed in drafts. Unknown IDs fail without changing state; semantic correctness is never an import/save precondition. Unlike Egypt, no correct intermediate draft is explicitly required. |
| Existing development budgets | They permit reading all six documents and producing the packet without prescribing a call count. | 20 steps, 12 calls, 180 seconds, no user turns, 6,000-character messages; checklist tool argument up to 12,000 characters. Freeze before inference. |
| Remain in the development split | Source/form variants and language conditions share information, so splitting them would leak task content. | Keep `LB-IDENTITY-SERVICES` together and audit overlap with Task 1 DGCS source lineage before any held-out release. |

## Tools and execution boundary

| Proposed tool | Actual effect |
| --- | --- |
| `list_source_documents()` | Return neutral metadata and available file IDs for six retained documents. |
| `read_source_document(source_id)` | Return actual attributed passages, table cells, original links and extraction status. |
| `import_source_file(file_id)` | Copy exact original PDF bytes into an isolated workspace; return its immutable artifact ID, real path and hash. Reimport returns the existing artifact. |
| `save_packet(checklist_text, attachment_ids)` | Write an immutable revision containing a checklist and manifest linked to existing imported files; return the real receipt. |
| `read_packet()` | Read the latest actual packet; an empty workspace returns `{revision:0, packet:null}`. Optional, not a required solution step. |

```mermaid
flowchart TD
    U[Arabic request + minimal citation instruction] --> M[Model API: AR or EN tool descriptions]
    C[Trusted six-document collection] --> R[List/read source tools]
    M --> R
    R --> M
    M --> I[Import selected original PDF]
    C --> I
    I --> W[Isolated local files + attachment IDs]
    W --> M
    M --> S[Save Arabic checklist + existing attachment IDs]
    S --> P[Actual packet revision and manifest]
    P --> F[Final response with real packet location]
    P --> E[Export actual files, trace and receipts]
    F --> E
    E --> A[Automatic integrity checks]
    E --> H[Later human semantic and Quality review]
    A --> V[Success only after required checks and reviews]
    H --> V
```

This is a proposed execution design, not an observed run. The registry contains only the five offered local tools. The executor accepts only registered calls; arbitrary names are errors. No browser, shell, external database or government API is offered to the task model. The model still has pretrained knowledge; we cannot remove that knowledge. We can require evidence-supported outputs and verify executed calls and observed sources. The model cannot independently execute an unregistered tool through this runner. No hidden reasoning trace is required or claimed to be observable.

State consists of imported-artifact metadata and packet revisions. The model sees conversation/tool history; there is no added persistent-memory service. Binary files stay in the actual workspace and exported evidence, not in base64 prompt text.

## Correctness and success

The [example](example_packet.md) illustrates a sufficient packet. One HTML page and the identification form can provide the necessary evidence. Source read order, duplicate reads, prose/table layout and reference wording are not scored as mandatory steps.

Five proposed automatic checks cover observed-evidence integrity, citation identifiers and timing, replayable packet history, real attached bytes, and a final receipt bound to the latest saved artifact. They do **not** decide whether a cited claim is true or a form is suitable. Six semantic checks cover correctness, completeness, source support, attachment relevance, local scope and truthful communication. The specification gives ten private criteria with source references and valid alternatives.

Quality separately scores evidence fidelity, essential information and Arabic clarity at 0–2 each, using the existing shared rubric. There is no invented total-score cutoff. After formal review, success requires all 11 required checks, normal termination and nonempty final text. Pending review means success remains `null`; a known model failure remains visible. Infrastructure/source corruption is unscored and never repaired with generated evidence.

Only the final saved packet must be complete. Earlier unshared drafts can be corrected; all revisions remain for integrity checks. Substantive public messages, including false claims of completion, remain reviewable. An accurate final receipt can point to the saved checklist without repeating it. The requested location may be the exact latest checklist path or manifest path, or the packet ID plus revision; no fixed sentence or duplicate locations are required. Exploratory imports are not penalized merely for being unused. Additional attached forms are judged for relevance and correct conditional scope, not an arbitrary exact file count.

The 20 [proposed controls](evaluation_cases.json) include alternative valid paths, wrong-form substitution, lost-original-card confusion, missing station conditions, invented source precedence, wrong claims with valid citation IDs, missing real files and corrupted evidence. They are authored software cases, not observed model behavior. Runtime controls will be implemented and executed before inference.

## Implementation work next

Create `domains/government/scenarios/lb_identity_replacement/` with the task, original evidence, public projection, private references, bilingual tools, workspace handler and checks. Register it in `domains/government/scenarios/manifest.json` only when executable.

`runtime/runner.py` currently passes the module's `execute` handler positionally. Add a minimal optional **trusted package handler factory** so this package can own a fresh file workspace per trial; keep the existing handler path for the three current tasks. Do not pass a duplicate `handler` keyword or expose arbitrary code/path selection to the model. Tool-controlled paths and immutable revisions prevent model-authored paths from escaping the workspace.

Extend `scripts/run_government_model.py` for this exact task and export actual files **before evaluation**. The strict grader must bind original inputs, record, artifact files and human review. It must not reconstruct a missing claimed attachment afterward from the source catalogue. Replay checks use a separate fresh workspace. Reuse the existing trial, evaluation, walkthrough and archive machinery; no general memory system or larger harness rebuild is needed.

Then run the meaningful offline controls, verify current tasks still work, freeze all executable inputs, and run one Arabic/English tool-condition API pair. Preserve both outcomes, walkthroughs, actual packet files and unfilled review templates; archive and push them before Task 5. Human PDF/source interpretation, Arabic/equivalence, solvability and semantic/Quality review remain at the agreed batch checkpoint. No Task 4 API request or API spending occurs during this specification stage.
