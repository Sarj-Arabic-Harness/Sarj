# Task 7 — Amman preparation runtime validation

Task `GOV-TA-JO-002-ar` is implemented as a generic Arabic municipal preparation-reference packet. **702 regression tests passed**, with **50 authored Arabic/English control-condition cases** and **18 rejected source-integrity corruption probes**. Construction checks found zero errors. The tested task/runtime inputs match commit `221ea1c3991c1216aa9bc254672dc48e7400ad10`.

The six tools expose complete readable source text, import the actual PDFs, and save/read real immutable packet revisions. The final packet must link both explicitly requested reference PDFs; incomplete drafts remain saveable. Citation checks verify observed page/line ranges and chronology, while semantic support stays a separate review. Export copies actual workspace files and cannot repair missing files after the run.

## Evidence and scope

The sources are the unchanged three-page Greater Amman service card and seven-page historical manual: **10 pages, 251 neutral lines and 14 inventory rows**. All readable printed text and screenshot content is retained. One tiny screenshot name remains explicitly unreadable rather than guessed; its original pixels are preserved. Runtime verification pins the PDFs, all page images, complete transcription and retrieval provenance. It uses only the Python standard library.

The earlier Amman audit correctly identified unsupported individual document-stage assignments. Its hold was a coverage-selection judgment, not proof that a bounded task was unsolvable. The user's instruction to complete Task 7 selects the supported scope: preserve unknown stages, generate a reference packet, and attach the original PDFs. No government facts were added to fill the gaps.

The required import-to-save dependency supports narrow local planning, as in Task 4. This adds a distinct municipal preparation task; it does not claim a new memory/recovery capability, access to an official application system, or automatic admission to the complex core.

## What was verified

- All **702 repository tests** passed in **552.198 seconds**, including the new registry/API binding and real-file exports. The focused logs record 11 runtime, 20 grading/software and 7 model/construction tests; these are included in the full suite.
- **25 distinct authored controls in both languages** passed: valid unknown stages and alternate paths, matched schemas/observations, actual copies and immutable revisions, unsupported stage claims, missing/forged PDFs, stale receipts, unobserved citations, corruption/export failure and response boundaries. Semantic fixture labels test evaluator behavior; they are not automatic semantic judgments or model scores.
- All **375 software input hashes** match the frozen commit. Both language conditions used unchanged inputs.
- **18 isolated corruption probes** rejected altered pinned inputs, generated text/manifest changes, missing images and an external symlink. Original evidence was never mutated.
- Independent AI inspection compared all ten source page images and the reference, checked citation ranges, tool-language structural parity and the exact frozen API previews. Human source/transcription and language-equivalence review remain pending.

[Retained validation logs](../../runs/government-amman-runtime-validation-20261104T153415.885301Z/) · [Fifty control-condition cases](../../runs/amman-preparation-software-20261104T152354.236968Z/summary.json) · [Machine-readable report](amman_preparation_validation.json) · [Task and evaluation package](../../domains/government/scenarios/jo_amman_demolition_preparation/README.md) · [API protocol](amman_preparation_api.md).

The prospective API pair uses `gpt-6-astra`, 8,192 output tokens per response, a 90-second request timeout and a 300-second task budget. Public messages and saved guides have separate 12,000-character limits. Exact sources, schemas, task criteria and budgets are frozen before inference. Human correctness, completeness, citation entailment, scope and Quality scores remain unfilled until reviewed.
