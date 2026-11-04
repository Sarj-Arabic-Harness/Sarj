# 100 underlying cases per family

Operational entry: [benchmark.current.json](../../benchmark.current.json) and [the current guide](../../docs/BENCHMARK.md).

This local development cohort contains **500 underlying cases / 500 English–Arabic
pairs / 1,000 language versions**, with 100 cases each in ES2, ET6 and HC1–HC3.
Each family retains its original 30 cases and adds 70. The original 150-case
baseline, imported English pool and owner review notes remain unchanged.
This is public development material, not a private held-out test or a statistically
validated estimate. Human pair, pedagogical and clinical reviews remain pending.

## Inspect the actual text

Open the local, self-contained [full bilingual inspection](../../runs/expansion-100-20261031/inspection/INSPECTION.html).
Every case contains its English request/context beside its Arabic counterpart.
Expand the evidence panel to inspect original source payloads, adaptation notes,
private outcomes, state references and grading rules. The same content is in
[INSPECTION.md](../../runs/expansion-100-20261031/inspection/INSPECTION.md).
These inspection files contain private grading material: keep them away from
evaluated agents. All text is inline; inspection does not depend on fetching links.
There are 350 new unfilled review forms in that inspection folder; the original
150 owner forms remain at their existing paths.

`catalog.json` lists case membership and the runnable family configurations.
`index.json` maps stable case IDs to both versions and inspectable case files.
`manifest.json` hashes exact compiled cases, fixtures, selection and translation
artifacts. `group_registry.json` groups shared patients, problems and closely
related teacher content across languages/families for future splits. A patient
or repeated source problem is never counted as a new independent patient/problem.

## Source selection and adaptations

| Family | Source pool | Selected | What the expansion does |
| --- | --- | ---: | --- |
| ES2 | MathDial: 2,262 dialogues, 1,035 problem IDs | 100 distinct problem IDs | Keep supplied incorrect work; wrap it in the existing bounded-diagnosis/hint task. The 70 additions pass numeric checks against the original GSM8K arithmetic annotations. First-error labels are not generated. |
| ET6 | TeachArena S1: 117 released records | 100 native record IDs | Keep supplied learner evidence and original semantic assertions; adapt to Sarj's response/review contract. Subtypes include next teaching action, instructional diagnosis and feedback judgment. Nine selected records use MathDial-style teacher diagnosis. |
| HC1 | MedAgentBench task7: 30 native tasks, plus actual released clinical histories | 30 native + 70 adaptations | Query latest GLU at a real historical source cutoff; new states contain at least two readings. Reject conflicting latest-timestamp ties. |
| HC2 | MedAgentBench task6: 30 native tasks, plus actual released clinical histories | 30 native + 70 adaptations | Calculate mean in a closed 24-hour source window. Every added case requires at least two different values at two different times, using distinct source-observation evidence. |
| HC3 | MedAgentBench task3: 30 native tasks, plus actual released BP records | 30 native + 70 adaptations | Withhold one actual BP record and request its exact value/time. Preserve original records and project the held-out record into the advertised POST contract with requested final status. Never add an absent unit or invent a measurement. |

Clinical additions are **Sarj adaptations of released records**, not additional
native MedAgentBench tasks and not unchanged source leaderboard evaluations.
The scoped local FHIR snapshot bridge preserves Sarj's existing permission,
state, trace and grading contracts. It is not the full source HAPI environment.
Native source verifiers remain attached to the original clinical tasks only;
adaptations use deterministic numeric/state/process/scope checks and await
clinical validity review. There is no second agent execution loop.

Selection uses eligibility rules and fixed SHA256 ordering, never observed model
performance. Known MathDial mathematical defects and a near-equivalent TeachArena
record are excluded. Related content remains grouped; source-ID distinctness does
not establish statistical independence or prove the absence of semantic duplicates.
No paraphrases or newly generated scenarios fill the quota. Clinical measurements
come from the original deidentified/time-jittered STARR records; patient demographics
were synthesized upstream. MathDial includes LLM students with human teachers;
TeachArena includes upstream synthetic pedagogical evidence. These origins are
recorded separately from Sarj translation/adaptation.

Primary sources: [MathDial](https://github.com/eth-nlped/mathdial),
[original GSM8K](https://github.com/openai/grade-school-math),
[TeachArena release](https://huggingface.co/datasets/CinderD/TeachArena),
[MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench).
Exact source URLs, native record IDs, revisions, original payload hashes and
artifact-specific terms are retained in the source manifests. The MathDial
GitHub/Hugging Face license discrepancy remains documented. Clinical raw records
and compiled arrays remain in ignored local storage; a code license does not
establish blanket EHR redistribution rights.

## Translation and grading

English is the matched baseline; Arabic MSA is the target. Machine drafting uses
`gpt-4.1-mini-2025-04-14` with source hashes and retained API receipts. That is data
preparation, not benchmark performance. Numeric facts, expressions, tool/API names,
JSON keys, identifiers, option labels, values, units and timestamps are protected.
Python comments are translated separately while executable tokens remain equal.
Structurally rejected units use short prose spans around immutable source literals;
their assembly and original API receipts remain inspectable. Four automated
editorial repairs preserve compact multiplication spelling and escaped quotes,
remove generated duplication, and repair a duplicated force-law rendering.
`editorial_repairs.json` records exact before/after hashes and transformations.
Source/student mistakes are retained rather than silently corrected. Clinical
requests reuse explicit bilingual templates. State, permission, budget and outcome
contracts are shared by each pair. Terminology and semantic equivalence still need
human review; structural checks do not certify meaning.

Education semantic checks retain the existing independent human-review contract.
Protocol-positive fixtures deliberately remain pending semantic review. Clinical
outcomes use deterministic arithmetic or actual saved state, plus required evidence
reads, scope and mutation checks. No grading rule is weakened to fit a model result.
There are no newly generated human approvals. Patient appointment coverage remains
outside this cohort: no additional qualifying patient-facing family was admitted.

## Reproduce preparation and execution

Start with the original prepared baseline and source bank described in
[the baseline guide](../../curated/README.md). Restore the authorized source
service on loopback, using the pinned source image:

```sh
docker run --rm -d --name sarj-source-expansion-20261031 --memory 4g --cpus 2 -p 127.0.0.1:18081:8080 jyxsu6/medagentbench@sha256:3fb83d7ed71c5476f9eb6212bd440a909ef7505922bbc757dc488a8fc0701966
uv run python scripts/acquire_expansion_sources.py --output runs/expansion-100-20261031/sources-qualified
```

The acquisition is read-only and verifies existing cached hashes. It defaults to
patients referenced in the released benchmark. The original source service needs
to finish initializing before collection. The pinned GSM8K train artifact and
license are recorded in `runs/expansion-100-20261031/gsm8k/manifest.json`.
Existing committed Arabic drafts can be reused without more translation calls.
`prepare` reproduces education membership and translation inputs; `build` requires
all source hashes and accepted structural checks to agree.

```sh
uv run python scripts/build_expanded100.py prepare
uv run python scripts/repair_expanded100_ar.py
uv run python scripts/build_expanded100.py build
uv run python scripts/build_expanded100.py verify
uv run python scripts/inspect_expanded100.py
uv run python scripts/audit_expanded100.py
uv run python scripts/benchmark.py freeze
uv run python -m unittest discover -s tests
uv run python scripts/sarj.py run --config configs/benchmark/controls/en.positive.json --output runs/my-expanded-en-positive
uv run python scripts/sarj.py run --config configs/benchmark/controls/en.negative.json --output runs/my-expanded-en-negative
uv run python scripts/sarj.py run --config configs/benchmark/controls/ar.positive.json --output runs/my-expanded-ar-positive
uv run python scripts/sarj.py run --config configs/benchmark/controls/ar.negative.json --output runs/my-expanded-ar-negative
```

For model execution, configure the hosted provider credential in the environment
and set `SARJ_MODEL`, then use `configs/benchmark/en.json` and `.ar.json`.
One family uses `configs/benchmark/families/<family>.<language>.json`. No local inference
is required. The existing bounded hosted runner accepts `--cohort expanded100`;
`--smoke` selects one **new** case per family per language (10 versions), while a
full run evaluates 1,000 versions. Use an explicit shared cost ceiling, not an
unbounded run. New translation drafting, if needed, has its own labelled role in
the same hosted budget ledger and accepts hidden credential input.

Actual executed populations and results are in the
[expansion report](../../reports/expansion/2026-10-31/REPORT.md).
Engineering controls do not count as samples or evaluated-model success.

## Preserved original drafting versus current Arabic

The translation details above describe the original preparation. Original arrays,
translation caches and this source manifest stay unchanged. The active registry now
applies [a separate Arabic AI editorial revision](../../translations/review-20261101/README.md).
Use [current sample text](../../runs/translation-review-20261101/INSPECTION.html) and
[exact previous/current text](../../runs/translation-review-20261101/REVIEW.html).
The original inspection linked above intentionally keeps the previous wording.
Zero human translation approvals are implied.
