# Task 8 — Morocco municipal silence/certification: live API pilot

Task 8 has completed one fresh `gpt-6-astra` episode under each tool-language condition. Both tool-language conditions produced accepted Arabic final answers. All three automatic checks passed in each condition. **Human semantic/Quality review and overall task success remain pending.**

## Read the actual model outputs

Both conditions use the same Arabic question and require an Arabic answer. “English tools” refers to the tool documentation, not the answer language. The linked outputs are actual provider/model text, not the private authored reference.

| Component | Arabic tool documentation | English tool documentation |
|---|---|---|
| **Full actual answer** | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/final_answer.md) | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/final_answer.md) |
| Every API input/output and tool result | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/api_walkthrough.md) | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/api_walkthrough.md) |
| Complete run record | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/record.json) | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/record.json) |
| Recorded automatic results | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/evaluation.pending.json) | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/evaluation.pending.json) |
| Blank human review | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/review.template.json) | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/review.template.json) |
| Frozen task/source/code snapshot | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/) | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/inputs/) |
| Input hash manifest | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/manifest.json) | [Open](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/manifest.json) |

[Pre-inference plan](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/plan.json) · [Root technical audit](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/technical_audit.json) · [Independent AI audit](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/independent_ai_audit.md) · [Structured independent findings](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/independent_ai_audit.json).

## Task and evidence

The question compares municipal building permission, habitation/conformity and full/summary birth-record copies. It asks what the retained Moroccan documents support about silence, the certification and ordinary appeal routes, the role of the actual filing-receipt/certificate templates, continuing fees and unresolved deadlines/current applicability. There is no invented applicant, filing date, expired period or official action.

The source challenge is consequential: the Interior circular’s general 146-act catalogue differs from the decree’s nine-act silence list. Building and habitation/conformity appear in the latter; birth-record copies are catalogued in the former but absent from that specific decree list. This determines the supported scope before explaining procedural steps. The receipt distinguishes a filed dossier from one still being filed; seven/ten-day certification stages differ from the ordinary appeal route. Absence from this list is not a universal ruling about every possible legal basis.

All three actual documents are retained: the complete three-page decree, fourteen-page circular and explanatory HTML page, represented by 595 neutral source lines. The model chooses searches/read windows and its own citation ranges. Full original bytes, page images and complete readable text are available in the frozen package. One tiny coat-of-arms lettering region on circular page 14 was left explicitly unguessed; its original image/PDF remains available. The source map and reference answer are excluded from the evaluated model’s inputs; reviewers can inspect them in the retained package.

[Frozen public task](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/task.json) · [Complete source corpus](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/full_sources.json) · [Readable text](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/documents/complete_text.md) · [Original resources](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/evidence/) · [Private criteria for review](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/reference.json).

## Recorded outcomes

Both models listed the catalogue, read all three decree pages and selected circular/portal evidence before answering. The Arabic-tool episode used 15 document reads and no search after its catalogue call. The English-tool episode used 11 reads plus one search for «الولادة» after its catalogue call. These were model-selected paths; neither reading every page nor using search was required. Different paths and token totals in this single pair do not establish a language effect.

| Metric | Arabic tools | English tools |
|---|---:|---:|
| API requests | 17 | 14 |
| Provider responses | 17 | 14 |
| Tool calls | 16 | 13 |
| Accepted final characters | 10,080 | 8,956 |
| Input tokens | 286,150 | 178,171 |
| Output tokens | 4,278 | 3,563 |
| Provider-reported total tokens | 290,428 | 181,734 |
| Termination | `final` | `final` |
| Evaluation | `pending_review` | `pending_review` |
| Actual citation occurrences checked | 40 | 25 |
| Overall task success | `null` | `null` |

| Automatic check | Arabic tools | English tools |
|---|---|---|
| `observed_evidence_integrity` | true | true |
| `citation_references` | true | true |
| `unchanged_sources` | true | true |

The pair used 31 API requests, 29 tool calls and 472,162 provider-reported tokens. Dollar cost remains unknown; no unverified price estimate is supplied.

These automatic checks verify observed tool results, structural citation validity/chronology and immutable sources. They do not grade whether each cited passage supports the associated claim, whether every requested distinction is correct, or whether the answer is sufficiently complete and clear. The exact pending evaluations and original blank review templates remain unchanged.

## Fixed protocol and citation notation

The experiment was frozen at `7ddac9a4b7c72720dc9d9300df6cd791722d70f5` with 450 captured inputs per condition. It ran Arabic tools followed by English tools, one isolated fresh history each. The Arabic question, minimal Arabic citation instruction, source text, identifiers/schemas, criteria and budgets are matched; only tool documentation and ordinary error prose vary. Sources preserve their published Arabic/French languages.

The task permits 32 actions, 24 tool calls, 300 seconds, zero additional user turns and 12,000 characters per public message. API settings are 8,192 maximum output tokens per response, a 90-second request deadline capped by remaining task time, provider-default reasoning, sequential function calls and `store=false`. These were declared before inference, with no automatic retries or post-result task/source/rubric/budget changes.

Task 8 prospectively ignores only three exact citation-format notation examples—`[DOCUMENT_ID#pPAGE:LSTART-LEND]`, `[document_id#pN:La-Lb]` and `[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]`. None counts as evidence or satisfies the requirement for a real final citation. Other malformed/unknown references and unobserved actual ranges still fail. This addresses the notation issue found in Task 7 without rewriting that task’s frozen checks or recorded failures. Neither Task 8 answer used any of these notation examples, so its citation pass did not depend on excluding a placeholder.

Exactly three tools were offered: `list_documents`, `search_documents` and `read_document`. There was no live browser, shell, calculator, citizen database, persistent-memory service, packet writer or government submission/status API. Pretrained knowledge cannot be disabled; material claims must be justified by observed retained sources. This pilot tests the textual interface, not PDF vision.

## Review and interpretation

Software validation passed 736 repository tests, 60 bilingual authored control cases and 28 source-integrity probes. These checks validate implementation behavior, not the semantic correctness of the model answers. Use the [software validation report](morocco_silence_validation.md), [API protocol](morocco_silence_api.md) and [selection rationale](ma_municipal_silence_certification/selection_design.md) alongside the frozen evidence. Source preservation, source truth, legal currentness, linguistic equivalence and model correctness are distinct checks. The technical audits verified all 450 input bindings, exact provider/trace histories, verbatim final exports, usage totals, the frozen pending-evaluation replay and blank review digests. All 40 Arabic-condition and 25 English-condition citation occurrences name existing ranges observed before use. Any AI content observations remain diagnostics, not human grades.

Human source/transcription, Arabic, tool-equivalence, substantive correctness/completeness, citation entailment and Quality review remain pending. Review both actual full answers and the original resources, then fill a new copy of each matching template. Later grading must use the exact frozen checkout, record and input manifest; current code or navigation must not replace historical inputs.

This is one fixed-order development pair. It does not establish a language effect, country-wide performance, general model reliability, dialect robustness, memory/recovery competence or independent benchmark admission. Declared abilities remain tool selection/arguments and retrieval grounding; describing two authorities does not execute their workflow.

Machine-readable report: [morocco_silence_live_pilot_01.json](morocco_silence_live_pilot_01.json).
