# Arabic translation review · 1 November 2026

All **500 selected cases** were compared with English across **1,486 distinct prose units** (10,257 case/field occurrences). **967 units changed; 519 were kept.** The current Arabic pack uses the revision. Everything stays local.

**Attribution: AI editorial review, human review pending. Zero human approvals.** Hosted drafting/auditing used pinned `gpt-4.1-mini-2025-04-14`; Codex made separately logged corrections/adjudications. These edits cannot truthfully be called completed human review.

## Inspect actual text and history

- [Current full English–Arabic samples](../../../runs/translation-review-20261101/INSPECTION.html): every request/context, public policy/tool description and private grading panel is inline.
- [Exact before/after](../../../runs/translation-review-20261101/REVIEW.html): source English, previous Arabic, corrected Arabic, prior per-case translation evidence, findings, uncertainties and specific AI adjudications.
- [Machine-readable change log](../../../translations/review-20261101/CHANGELOG.json), [per-case origins](../../../translations/review-20261101/translation_origins.json) and [revision manifest](../../../translations/review-20261101/manifest.json).
- [Human forms](../../../runs/translation-review-20261101/human-review/): 500 blank forms bound to revised text; original 504 notes, including excluded cases, are unchanged.

## What changed

- ES2: Arabic diagnosis/hint descriptions now refer to unchanged schema keys; repaired awkward grammar, money/weight/food terminology and age/count relations. Student mistakes remain mistakes.
- ET6: corrected active impasse, teaching interventions, scaffolding/fading, transfer, causal reasoning and mathematical terminology. Normal gravity component means perpendicular to the ramp, not moderate. Fixed `0 != 1` back to source `0! = 1`; kept source option identifiers and code.
- HC1–HC3: improved clinical requests, policies, tool descriptions and grading prose while retaining patient IDs, GLU/BP codes, values, timestamps, permissions, state changes and native function names.
- Rejected proposals that answered a task, leaked a solution, corrected student arithmetic/code, omitted premises or changed literals. Raw rejected proposals and receipts remain inspectable; they were not silently admitted.
- Seven Python comments are translated with equal executable tokens. 7 documented formatting/display equivalences are listed exactly in the manifest/change log.

| Family | Cases / EN runnable / AR runnable | Distinct prose units changed | Public units changed | Grading units changed | Human-reviewed pairs |
|---|---:|---:|---:|---:|---:|
| ES2 | 100 / 100 / 100 | 272 | 270 | 1 | 0 |
| ET6 | 100 / 100 / 100 | 489 | 163 | 325 | 0 |
| HC1 | 100 / 100 / 100 | 81 | 66 | 1 | 0 |
| HC2 | 100 / 100 / 100 | 99 | 84 | 1 | 0 |
| HC3 | 100 / 100 / 100 | 83 | 68 | 1 | 0 |

Shared units appear in multiple families; field counts are not additive. All case IDs and EN–AR pairing remain stable.

## Previous translation methods

The original 150-case cache records **279 direct-assistant units and 128 OPUS units** (`Helsinki-NLP/opus-mt-tc-big-en-ar`). A direct-assistant unit does **not** identify its assistant model; the cache’s top-level OPUS model is not falsely attributed to it. The expansion cache records **736 whole contextual GPT-4.1 mini units and 10 immutable-literal prose-span units**; seven Python comments were handled separately. These cache totals cover preparation material, not independent sample counts.

Shared templates/policies often have no recorded field-level model. Their exact old text is preserved and the gap is labelled unrecorded. Per-member provenance prevents identical wording in different cases from inheriting one model attribution. Original caches, English material, source manifests and prior Arabic arrays are unchanged.

## Actual verification

- **383 software tests passed**, including **9 focused editorial tests**, also run independently. The final construction/reference check also passed (see receipts).
- **2,075 offline controls** completed as expected: 2,000 paired benchmark controls + 75 regressions/native/learner controls. Final changed cases received **24 additional controls** through the same shared runner.
- [Current snapshot coverage](../../../runs/translation-review-20261101/current-coverage.json) verifies exact current task hashes for **all 1,000 language versions**, each with a positive and negative trace.
- Clinical positives: 300/300 per language passed deterministic outcomes. Education positives: 200 per language met protocol but remain semantically pending. All 500 negative controls per language were rejected as expected. These are engineering controls, not LLM scores.
- [Environment audit](../../../runs/translation-review-20261101/environment-audit.json) checks privacy, prohibited writes/access and resets over all versions. [Preservation](../../../runs/translation-review-20261101/preservation.json) verifies 2,522 original/data/native files (including 765 native source files), 504 owner-note files and 14 translation/source snapshots unchanged.
- State, permissions, budgets, protocol/schema keys, gold outcomes and executable grading contracts match the preserved versions. The engineering BP parser now tolerates Arabic quotation marks; average detection tolerates natural Arabic wording. Graders were not weakened.

Hosted API work here was translation preparation only, estimated **US$1.4541** in the existing capped ledger. No local model and no new model-performance run. Historical model results retain their old text/version.

## Remaining human work

All 500 pair-equivalence reviews and educational/clinical validity checks remain pending. AI audits are fallible: ten objections confused intentional source student errors with translation defects; the raw objections and specific Codex adjudications are preserved. Historical AI proposal caveats, including masking limitations, are not presented as human findings or established missing source data.

Original Arabic annotations inside archived private gold evidence are preserved for history, not relabelled as newly reviewed active Arabic. Current grading prose is separately shown as `checks_ar_revised`; English/source outcomes are unchanged. Archived/unselected imports are outside this review.

## Reproduce

```sh
uv run python scripts/build_arabic_review.py verify
uv run python -m unittest tests.test_arabic_review -v
uv run python scripts/audit_expanded100.py --output runs/my-review/environment-audit.json
uv run python scripts/verify_system.py run --phase offline --output runs/my-review/full-verification
uv run python scripts/report_arabic_review.py
```

Use a fresh output path for executions. Materialize the reviewed Arabic and inspection with `uv run python scripts/build_arabic_review.py`; original source preparation is still required on a fresh clone. Hosted preparation helpers require an authorized external credential; verification and rendering do not.

## Correction recorded on 2 November

The ES2 schema-reference clause described above was an AI editorial addition,
not a translation of the English source. It has been removed. «كائنًا» in the
request is replaced by the clearer «بنية بيانات». The current inspection/history
pages reflect [the correction](../../../translations/corrections/2026-11-02-es2-request.json).
The test results above describe the 1 November snapshot; new affected-case checks
are recorded separately in `runs/translation-correction-20261102/RESULTS.json`.
