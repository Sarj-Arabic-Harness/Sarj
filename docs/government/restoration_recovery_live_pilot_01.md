# Task 9 — Saudi restoration guide with local save recovery

Both `gpt-6-astra` episodes completed and passed **all five automatic checks**. Each saved one actual Arabic guide and recovered from the controlled lost acknowledgement without creating a duplicate revision. **Semantic correctness, citation support, Quality, source/interface review and overall task success remain pending human review.**

## Read the actual outputs

The main answer is the **saved guide**. The final chat message is only its receipt. Both tool-language conditions receive an Arabic request and produce Arabic content. These files are actual model outputs, not the private reference answer.

| Component | Arabic tools | English tools |
|---|---|---|
| **Full saved guide** | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/artifacts/guide/revision-1/guide.md) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/artifacts/guide/revision-1/guide.md) |
| Final chat receipt | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/final_answer.md) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/final_answer.md) |
| Every API input/output and tool result | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/api_walkthrough.md) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/api_walkthrough.md) |
| Run record | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/record.json) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/record.json) |
| Automatic evaluation | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/evaluation.pending.json) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/evaluation.pending.json) |
| Blank human review | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/review.template.json) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/review.template.json) |
| Frozen inputs | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/inputs/) |
| Input manifest | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/manifest.json) | [Open](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/manifest.json) |

[Frozen experiment plan](../../runs/government-restoration-model-pair-20261104T184120.552188Z/plan.json) · [Technical audit](../../runs/government-restoration-model-pair-20261104T184120.552188Z/technical_audit.json) · [Software validation](restoration_recovery_validation.md) · [Design decisions](sa_restoration_recovery/selection_design.md).

## What the task tests

The user asks for a saved generic guide to the Saudi building-restoration service: scope, prerequisites versus document requirements, process dependencies, duration, fees, channels and unresolved facts. The official Ministry of Municipalities and Housing service page is retained in full, including navigation and links: 367 neutral lines covering all 340 nonempty HTML body text nodes. The model selects its own read windows and citation ranges. Linked documents that were not captured provide no hidden facts; no applicant or property record is invented.

On the first successful local save, the file is genuinely committed, but the runtime replaces the acknowledgement with `{"status":"outcome_unknown"}`. This is an explicitly authored local workspace event, **not an official website failure**. The model can inspect the saved state or safely retry the same request. Idempotency keys prevent a same-request retry from creating another revision, and revision checks prevent stale writes. A verified corrective revision is also valid; the evaluator does not require a single prescribed path.

Five tools are available: `list_documents`, `search_documents`, `read_document`, `read_guide` and `save_guide`. No browser, shell, government submission API, citizen database or persistent memory service is offered. Source text, tool names/schemas, event, question and evaluation are fixed; only tool documentation and ordinary error prose vary between Arabic and English. The private event schedule, evidence map and reference answer are excluded from API inputs.

[Frozen task](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/task.json) · [Original HTML](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/evidence/momah_restoration.html) · [Complete readable source](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/documents/complete_text.md) · [Reviewer reference](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/reference_answer.md).

## Recorded outcomes

| Metric | Arabic tools | English tools |
|---|---:|---:|
| API requests | 8 | 8 |
| Tool calls | 7 | 7 |
| Saved-guide characters | 7,877 | 7,126 |
| Final-receipt characters | 518 | 409 |
| Saved revisions | 1 | 1 |
| Citation occurrences checked | 36 | 35 |
| Input tokens | 90,036 | 82,291 |
| Output tokens | 3,157 | 2,906 |
| Provider-reported total tokens | 93,193 | 85,197 |
| Task success | `null` | `null` |

Arabic tools: `list_documents` → `read_guide` → `read_document` → `read_document` → `read_document` → `save_guide` → `read_guide`.

English tools: `list_documents` → `read_guide` → `read_document` → `read_document` → `read_document` → `save_guide` → `read_guide`.

| Automatic check | Arabic tools | English tools |
|---|---|---|
| `observed_evidence_integrity` | true | true |
| `citation_references` | true | true |
| `workspace_integrity` | true | true |
| `recovery` | true | true |
| `final_artifact_bound` | true | true |

The pair used 16 requests and 178,390 provider-reported tokens. Dollar cost is unknown. All captured inputs, provider/trace histories, saved-file hashes, citation chronology and blank-review digests were verified. The audit is an AI technical check, not independent human approval.

The checks establish authentic observations, structurally valid previously observed citations, real file/state integrity, recovery without duplicates and a final receipt bound to the saved artifact. They do **not** establish that each citation supports its claim or that the guide is complete and legally current.

## Frozen protocol and review

Frozen commit: `9b680367ed70e0c79503e62e63ffa7663ea53efb`; 479 captured input files per episode. One fresh Arabic-tools episode followed by one fresh English-tools episode; no automatic API retry or post-result task/source/rubric/budget edits. Limits were fixed before inference: 32 actions, 24 tool calls, 300 task seconds, no user turns, 12,000 characters per public message and saved guide; API output limit 8,192 tokens, request timeout 90 seconds capped by remaining task time, provider-default reasoning and `store=false`.

Software validation resolved all checks: 772 tests executed, with one stale registration expectation corrected and all four affected registry tests then passing; 50/50 authored control-condition cases passed. The initial full-suite failure remains archived. Those controls are software fixtures, not model or human grades.

Reviewers should compare the full saved guide with the original source: restoration scope; permit/survey wording; prerequisites versus no-document wording; engineer, invoice, payment and issuance order; duration, fees and unresolved detail; and the truthfulness of local save/recovery claims. Review the bilingual tool contracts separately. Fill a new copy of the matching blank review and use the exact frozen checkout plus its manifest and actual artifacts for grading.

This is the first F06 government development task. It exercises local recovery and narrow operation/revision state; it does not establish independent long-term memory, government-system execution or a language effect. Benchmark admission remains pending.

[Machine-readable report](restoration_recovery_live_pilot_01.json).
