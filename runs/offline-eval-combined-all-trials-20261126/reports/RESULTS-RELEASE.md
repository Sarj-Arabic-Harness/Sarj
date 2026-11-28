# Seven-model evaluation records

This directory contains the saved results for 3,500 model–task assignments. Of 3,478 eligible trials, 1,330 passed and 2,148 failed. The study excludes 22 infrastructure interruptions.

| Material | Coverage |
| --- | --- |
| [Results guide](Sarj-results-explained.md) | Trial pass rates, semantic judging, tools, costs and coverage |
| [Strict outcomes](combined-strict/per-trial.csv) and [evidence rows](combined-strict/check-evidence.csv) | Every assignment and all 37,301 required-check or normal-completion decisions |
| [Model](combined-strict/per-model.csv), [domain](combined-strict/by-domain.csv) and [capability](combined-strict/by-capability.csv) results | Numerators and applicable denominators |
| [Tool calling](tool-calling/by-model-combined.csv) | Native reference constraints, schema validity, per-trial operation groups, event indices and observed tool returns |
| [Communication ratings](communication-quality/by-model.csv) | Total points and trial counts for all 2,779 trials with a native communication rubric |
| [Merged semantic judgments](../ai-assisted-review/merged-semantic-verdicts.jsonl) | 2,880 trials with criterion-specific decisions, evidence references, per-item authorship and original checkpoint digests |
| [AI-assisted review](../ai-assisted-review/semantic-item-review.json) | 1,719 reviewed items. The deferred folder and subsequent overlays retain the decisions on deferred evidence. |
| [Baseline](baseline/original) and [trajectory metrics](baseline/trace-metrics.csv) | Original native grades, eligibility, operational and economic coverage |
| [Human validation status](semantic-human-validation/summary.json) | 172 blinded items from 147 sampled trials, plus three separate targeted cases. Zero human ratings had been returned. |
| [Release manifest](result-file-manifest.json) | Original and published SHA-256 digests, judge protocol ID and verified coverage |

The semantic-judge protocol directory contains published-checkpoints.jsonl with the original three-way status for each trial. Accepted decisions retain their original vote and evidence references. Merged decisions retain their original or AI-assisted attribution. Anonymized-receipts.jsonl contains one row per distinct priced receipt, with a SHA-256 reference in place of the provider's receipt identifier. The known total is $30.42737640 for 2,783 accepted calls and 439 rejected calls. Billing for eight unconfirmed timeout submissions is unknown.

For redistribution, verdicts and review records expose criterion IDs, categorical decisions, numeric scores and evidence identifiers. Free-text rationales can quote source material and are retained with the controlled originals. The 100 healthcare task IDs use consistent, non-identifying aliases across the roster and trial reports. The original checkpoint digests link the released values to those originals. Raw provider responses, local worker and authentication state, clinical evidence packets, and the human reviewers' assignment keys are retained separately. Original run and packet digests in scientific provenance describe the source evidence. The release manifest separately identifies the published bytes.

The original baseline and intermediate AI-review overview describe earlier grading stages. The final deferred overlay resolves its remaining 282 open checks. Use the combined-strict results and merged semantic judgments for the completed study. Human validation was pending.
