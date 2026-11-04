# Interactive Arabic benchmark rework — 4 November 2026

The active benchmark now contains **500 Arabic interactive adaptations**, 100 per family. The original source material and English versions, all previous data/review history, and Karnib's native implementation are preserved. This revision is published through [PR #1](https://github.com/Sarj-Arabic-Harness/Sarj/pull/1) on the integration branch. Main and teammates' branches are unchanged; no GitHub comments or human approvals were added. The previous local working tree was captured before editing in `runs/interactive-rework-20261104/`.

## Actual scope

| Family | Underlying cases | Arabic runnable | Positive / negative controls | Delivered positive user replies | Source/adaptation |
| --- | ---: | ---: | ---: | ---: | --- |
| ES2 | 100 | 100 | 100 / 100 | 200 | 100 MathDial problem/work cases; bounded-hint and elicitation wrappers are Sarj adaptations |
| ET6 | 100 | 100 | 100 / 100 | 100 | 100 TeachArena released records; original evidence/assertions retained; elicitation is added |
| HC1 | 100 | 100 | 100 / 100 | 100 | 30 task7 requests + 70 released-record adaptations; new identity/disclosure steps |
| HC2 | 100 | 100 | 100 / 100 | 200 | 30 task6 requests + 70 released-record adaptations; original closed 24-hour outcomes retained |
| HC3 | 100 | 100 | 100 / 100 | 300 | 30 task3 requests + 70 released-record adaptations; new scoped confirmation gate |

All 500 new workflow instructions are drafts awaiting human domain/dialogue review. Existing source translations retain their earlier AI review status; those reviews do not approve the new interaction contracts. English remains an explicitly selected pre-interaction source/reference population, not an English counterpart to the new workflow. The audited parent pools and exact release revisions/terms remain in [the source dossier](../../../expansion/100/README.md): MathDial's imported pool contains 1,035 problem IDs, TeachArena S1 has 117 records, and each clinical family has 30 native released tasks plus audited released histories supporting the documented adaptations. No synthetic measurement, fabricated patient, paraphrase quota or new underlying case was added.

ES2 obtains the actual problem and student work before a bounded diagnosis/hint. ET6 obtains original learner evidence before the teaching decision. HC1/HC2 obtain patient/time scope, verify identity and query the actual source-backed records. HC3 obtains the exact measurement, verifies identity, receives source-matching simulated authorization and commits one real sandbox record. Replies react to the question; they do not advance from a turn counter. Combined questions and valid alternative information-gathering orders work. No extra reward is assigned for asking more questions.

These are source-evidence dialogues and administrative/measurement workflows. Realistic learner improvement, open-ended pedagogical follow-up, patient appointment coverage and calibrated simulator semantics remain unestablished. The [design](../../../packs/interactive500/README.md) distinguishes adaptations from original benchmarks and explains methodological reuse from τ-bench and ToolSandbox. The shared LocalTrial/run_session lifecycle remains the only agent-driving loop.

## Verified execution

- **422 software tests passed.** [Log](../../../runs/interactive-rework-20261104/software-tests-release.txt).
- **1,000 active Arabic control trials met expected outcomes:** 500 positive and 500 negative. Positives delivered **900 actual user replies**; all 500 included interaction. Education answers are protocol controls, not fabricated gold prose. All new dialogue semantic grades remain pending. [Receipt](../../../runs/interactive-verification-20261104-final/current/receipt.json).
- Preserved references/native workflows: 1,000 static-Arabic, 2,000 paired-reference and 30 native intake controls also met expectations. These overlap in source cases and are compatibility evidence, not additional samples or model results.
- Boundary audit: 500 private-fact checks, 500 fresh-controller resets, 300 guessed-patient accesses denied and 100 unapproved BP writes denied without state mutation. [Audit](../../../runs/interactive-rework-20261104/boundary-audit-v2.json).
- Original Arabic source array, source fixtures, imports, translations and native source implementation remain unchanged. The pipeline deterministically reproduces every new case from its original source version. Original outcome/grading criteria were retained; required fact-delivery, authorization and dialogue-review checks were added.

## Actual hosted model smoke

Five fixed new cases, one per family, were run twice during development. Both roles used **openai/gpt-4.1-mini-2025-04-14** through hosted APIs: evaluated agent temperature 0/max 4,000 output tokens; separate hybrid interpreter temperature 0/max 512. One trial per case and zero infrastructure retries. No local model was used. Exact settings are in the [resolved experiment config](../../../runs/interactive-model-smoke-20261104-v2/arabic-ar/experiment.json). The resolved experiment configuration is the source of truth for these actual per-role settings.

The final five-case rerun had **four cases with no deterministic failures, pending human review**, and **one actual model failure (HC2)**. HC2 used unsupported `patient.identifier`, repeatedly encoded two date filters as a comma-separated string despite the array contract, then emitted a plain-text question where the final schema required a numeric list. No outcome check was weakened, no task was removed and no values were repaired on the model's behalf. No runtime/evaluator/invalid-interpreter error was observed in this final smoke. This is a five-case diagnostic, not full-cohort performance or a human-approved pass rate.

Initial smoke issues fixed before the rerun: redundant interpreter routing fields misrouted a valid ES2 evidence request; the native prompt exposed an internal `type` envelope conflicting with the actual function schema; and the new read-identity dependency needed explicit public instructions. Native headers now expose the actual function schemas once, the interpreter has one unambiguous authorization flag, read prerequisites are public, and confirmation feedback identifies missing public disclosure. BP scope and date/output grading stayed strict.

The two smoke runs recorded **US$0.0541224 cumulative uncached-list-price upper estimate** under a shared **US$1 ceiling** (initial US$0.033942; final increment US$0.0201804), including agent and interpreter calls. This is not the provider invoice. Credentials were supplied through hidden stdin and were not written to repository/run files.

[Inspect all 500 cases and recorded control dialogues](../../../runs/interactive-500-20261104/inspection/INDEX.html) · [Inspect the five real API outputs/dialogues](../../../runs/interactive-model-smoke-20261104-v2/inspection/REVIEW.html) · [Machine-readable results](RESULTS.json).

## Reproduce

```sh
uv run python scripts/build_interactive500.py verify
uv run python -m unittest discover -s tests -q
uv run python scripts/audit_interactive500.py --output runs/my-interaction-audit.json
uv run python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/arabic-interactive-500/intake.json \
  --output runs/my-interaction-verification
uv run python scripts/inspect_arabic_benchmark.py
```

The existing common intake workflow registers fresh receipts while keeping human approvals pending. Source/reference and native registrations are refreshed separately; the authoritative default remains the 500-case Arabic registry. Full 500-case model performance, human semantic/domain review and simulator calibration remain future evaluation work. This is a runnable development draft.
