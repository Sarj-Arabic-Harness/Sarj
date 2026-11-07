# Task 80: raw-amount sign comparison

The public request asks for signs to be explained but does not mandate positive magnitudes for raw source amounts. The initial private checker compared their signs literally. This could reject an equivalent statement/deduction representation even when the amount and all net results agree.

The correction compares magnitudes for four raw input categories in each year: exempt dividends, expenses relating to exempt income, eligible interest expense and interest income. Net quantities, carry balances, limits, explicit addbacks and accounting adjustments keep their signed expectations. A wrong amount or reversed net/accounting adjustment still fails. Human review must assess whether the explanation uses signs consistently.

The agent-visible request, tools, official sources, API responses, saved files, records and original evaluations are unchanged. Only two private evaluator files are overlaid onto each episode’s frozen tree. Every original evaluation is first reproduced exactly in an isolated offline interpreter. The correction applies to all four Task 80 attempts, with zero model calls or human ratings.

| Attempt | Tools | Original required findings | Corrected required findings | Evidence |
|---|---|---|---|---|
| initial | ar | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | [Original](initial-ar/original_evaluation.json) · [Corrected](initial-ar/corrected_evaluation.json) · [Provenance](initial-ar/provenance.json) |
| initial | en | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | [Original](initial-en/original_evaluation.json) · [Corrected](initial-en/corrected_evaluation.json) · [Provenance](initial-en/provenance.json) |
| followups | ar | citation_references, structured_results | citation_references | [Original](followups-ar/original_evaluation.json) · [Corrected](followups-ar/corrected_evaluation.json) · [Provenance](followups-ar/provenance.json) |
| followups | en | citation_references, structured_results | citation_references | [Original](followups-en/original_evaluation.json) · [Corrected](followups-en/corrected_evaluation.json) · [Provenance](followups-en/provenance.json) |

Both initial attempts still fail because their required artifacts were not produced. Both repeats now pass the checked numeric values, but still have citation findings. No attempt becomes human-approved or semantically scored.
The [16 workspace tests](workspace_tests.log) cover existing registered workspace tasks and a new four-case test: explained signs accepted, wrong magnitude rejected, wrong net sign rejected, wrong accounting adjustment sign rejected. The [post-correction Arabic/English authored controls](../../../runs/government-task80-sign-controls-20261107/README.md) make no hosted model calls.
[Plan and overlay hashes](plan.json) · [Structured summary](summary.json) · [Exact offline procedure](reevaluate.py) · [Shared checker overlay](workspace_checks.py) · [Task-specific acceptance rule](expected_results.json) · [Original live report](../batch08_live_pilot.md)
To reproduce into a new directory from the repository root:

```sh
.venv/bin/python docs/government/task80_sign_correction/reevaluate.py --root . --overlay-dir docs/government/task80_sign_correction --output /tmp/task80-sign-review-new
```
[Correction archive hashes](../task80_sign_correction_archive.json) preserve this separate analysis. The original batch archive remains independently verifiable.
