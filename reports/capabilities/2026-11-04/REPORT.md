# Education and healthcare capability revision — 4 November 2026

Implemented locally on `integration/team-benchmark-alignment`; nothing pushed or merged.

**530 Arabic development cases: the preserved 500 plus 30 released TeachArena S2 LMS workflows.** The original five families retain 100 each; ETW is a 30-case coverage extension, not a claim of a uniformly balanced six-family cohort. No scenarios were generated to fill a quota. All eight requested capability categories now have explicit scenarios/checks across the two domains, within the limits below.

| Family | Source material available | Selected / runnable AR | Human reviewed |
|---|---|---:|---:|
| ES2 | MathDial: 2,262 released rows, 1,035 problem IDs | 100 | 0 |
| ET6 | TeachArena S1: 117 released records | 100 | 0 |
| HC1 | MedAgentBench task7: 30 native cases + 70 selected source-history adaptations | 100 | 0 |
| HC2 | MedAgentBench task6: 30 native cases + 70 selected source-history adaptations | 100 | 0 |
| HC3 | MedAgentBench task3: 30 native cases + 70 selected source-record adaptations | 100 | 0 |
| ETW | TeachArena S2: 137 records; 37 engineering-eligible in this integration | 30 | 0 |

English source payloads and the original 500 runnable English reference versions remain intact. The current interaction/perturbation profiles are Arabic-only, not matched new English runs. The original 500 Arabic revisions remain unchanged; new LMS text has 598 translated source passages (API drafts plus one labelled assistant correction), with semantic review pending.

The LMS pack uses 25 released Canvas/analytics tools and persistent mock state, with actual source ENV/PROCESS checks. One profile is selected per underlying case: **344 normal, 43 correction, 143 recovery**. Teacher corrections change draft-only permission into execution; BP corrections replace a provisional supplied value before consent/write. Recovery injects one uncommitted failure into the first valid LMS read or required clinical identity lookup. Source tasks, tools, values and final clinical outcomes remain source-backed; these interaction perturbations are explicitly Sarj adaptations, not additional imported cases.

One shared Sarj lifecycle drives every case. Karnib’s source, tools, state/permission contracts and candidates were preserved. The LMS adapter uses pinned released runtime/tool primitives; no second agent execution loop, real Canvas account or external messaging service was added. English lexical/content criteria remain under the existing two-human review contract. Deterministic Sarj adaptations check actual reads/writes, advisor routing, and successful student/course reads instead of the release’s incomplete access-log sidecar.

## Actual verification

Software: **436 tests passed**. Receipt-bound controls: **5090 / 5,090** completed in the final verification epoch. The target comprises 1,060 current Arabic controls and 4,030 compatibility controls over preserved source/native revisions. These overlap in source cases and are not model trials or additional benchmark samples.

Positive controls exercise actual source tool effects; negatives must fail named checks. Tests cover resets, scope/consent, prohibited mutations, hidden facts/gold, corrections, recovery, lossless state traces, source hashes/selection and native provider schema serialization. All 13 saved API trials were also regraded with the corrected current grader: statuses unchanged, with no new API calls; see [GRADER_PARITY.json](GRADER_PARITY.json).

**Hosted API: 13 trials on 12 distinct cases**, covering six families and every retained normal/correction/recovery profile. Model and separate hybrid interpreter: `gpt-4.1-mini-2025-04-14`, temperature 0, agent 4,000 output tokens, interpreter 512, one trial/config and zero infrastructure retries. No local LLM inference.

| Family | Distinct API cases | No deterministic failure; human pending | Model failures |
|---|---:|---:|---:|
| ES2 | 1 | 1 | 0 |
| ET6 | 1 | 1 | 0 |
| HC1 | 2 | 2 | 0 |
| HC2 | 2 | 0 | 2 |
| HC3 | 3 | 3 | 0 |
| ETW | 3 | 2 | 1 |

**Still failing:** two HC2 cases concatenate FHIR date bounds into invalid strings and then return schema-invalid final prose. One ETW case repeatedly retrieves records but never creates the required quiz or sends the required message. Its recovery step passes after the harness fix. Nine other latest case attempts have no deterministic failure; they are **pending human review, not certified passes**.

**Harness/source issues fixed:** recovery now follows the first valid LMS read rather than a particular reference tool; the student-access grader now accepts actual valid analytics reads; the tool-schema audit preserves optional-only schemas exactly; consent and state checks remain strict. LMS traces use lossless hash-bound deltas: the real rerun record shrank from ~55 MB to ~6 MB, with state reconstruction verified. An intermediate native check hit shared-cache interference during parallel software testing; native checks are run serially for final receipts.

API accounting uses the configured uncached-rate upper estimate, not the provider bill: **US$0.216986** model/interpreter calls plus **US$0.247276** translation calls = **US$0.464263**, under one shared US$1 ceiling.

## Remaining review and limits

Human translation/domain/simulator/content validity approval remains pending. TeachArena is upstream synthetic mock LMS data, and its semantic labels/content still need review; GR-07 also retains an upstream display-name discrepancy for the same stable student ID. Clinical planning is currently a short prerequisite sequence. Memory/state coverage is within-trial. Ambiguous post-commit recovery, adaptive learner improvement and a qualified patient-facing appointment family are not established. This is public development data, not a private held-out or statistically sufficient benchmark.

## Inspect and reproduce

- [All 530 Arabic samples, private source facts, outcomes, tools and engineering traces](../../../runs/capability-implementation-20261104/inspection/INDEX.html)
- [The 12-case API smoke](../../../runs/capability-model-smoke-20261104/inspection/REVIEW.html) and [the corrected recovery rerun](../../../runs/capability-model-smoke-20261104-recovery-fix/inspection/REVIEW.html)
- [Contracts, coverage and commands](../../../docs/CAPABILITY_WORKFLOWS.md)
- [Case array](../../../packs/capabilities/ar/tasks.json), [source audit](../../../packs/teaching_workflows/source_audit.json), [intake](../../../benchmark_intake/submissions/arabic-capabilities/intake.json)
- Primary artifact: [TeachArena pinned release](https://huggingface.co/datasets/CinderD/TeachArena/tree/d9a673dc7c32d45df6c08a05e70d276da9e8a164); method references and artifact-specific terms are linked in the pack guide.

```sh
uv run python -m unittest discover -s tests
uv run python scripts/verify_capability_sources.py
uv run python scripts/sarj.py benchmark verify --intake benchmark_intake/submissions/arabic-capabilities/intake.json --output runs/my-verified-controls
uv run python scripts/run_hosted_benchmark.py --smoke --cohort expanded100 --max-usd 1 --output runs/my-api-smoke
```

Configure API credentials outside files. Fresh-clone clinical source preparation follows the linked repository guide. Verification output directories must be fresh.
