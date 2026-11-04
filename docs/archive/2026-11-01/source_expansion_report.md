# Source expansion: data, tasks and execution

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

This is the first expansion snapshot. The [coverage correction](coverage_correction_report.md)
supersedes its active selection and configurations after the user's distribution
feedback. The 823-source pool and 332-case QA population are retained as reserves.

25 October 2026. Local expansion on `sarj-development`; no push in this step.

**823 English source-case records are imported, across 15 mapped families. 332
self-contained text cases have an executable QA pack.** The original 48 Arabic
development cases remain in their existing packs. The new executable families
are **ES1 adaptive explanation** and **ET6 pedagogical judgment**; ES2 also gains
210 executable English cases. The other source families are prepared imports
whose environment/modality dependencies are recorded explicitly.

These are development data, not a validated Arabic benchmark release. Imported
upstream synthetic material remains labeled synthetic. No new Sarj-written
scenarios, gold solutions or claimed human reviews were generated for this batch.

## Source accounting and reuse

| Released source | Imported cases | Runnable English QA | What is retained/reused | Origin and terms |
| --- | ---: | ---: | --- | --- |
| [MathDial paper](https://aclanthology.org/2023.findings-emnlp.372/) / [data](https://github.com/eth-nlped/mathdial/tree/b06c020a0a1f57a87577fec33e657b63e7eb476e) | 200 | 200 | Original problem, student attempt, solution and teacher dialogue. Distinct qids, excluding all eight pilot source qids. New bounded-hint request and human rubric are explicit Sarj adaptations. | Human teachers with LLM students; GSM8K ancestry. Pinned GitHub CC BY-SA 4.0 declaration retained; card discrepancy and GSM8K MIT notice remain documented. |
| [TutorBench public sample](https://huggingface.co/datasets/tutorbench/tutorbench/tree/2fbfd33b5aae7ea2cfc8e46832fea78911bc4b7b) / [paper](https://arxiv.org/abs/2510.02663) | 30 | 15 | Source problem, prior explanation where present, learner follow-up, exact per-case rubric criteria and original image bytes. | Expert-authored sample; CC BY-NC 4.0. The public download is 30 cases, not the paper's 1,490-case total. |
| [TeachArena release](https://huggingface.co/datasets/CinderD/TeachArena/tree/d9a673dc7c32d45df6c08a05e70d276da9e8a164) / [paper](https://arxiv.org/abs/2605.14322) | 354 | 117 | All 100 situated tutoring, 117 judgment and 137 workflow tasks; source public requests, private student models/criteria, LMS database and policies. | Upstream synthetic LMS; CC BY 4.0. Conversation and LMS execution are still required for the non-QA stages. |
| [MedAgentBench tasks and setup](https://github.com/stanfordmlgroup/MedAgentBench/tree/99260117137b09f04837a8c18d18a1107efa55ae) / [paper](https://arxiv.org/abs/2501.14654) | 180 | 0 | All 30 instances each of identity, age, supplied BP entry, recent lab lookup, time-window average and latest measurement. Original instructions/context/solutions where supplied and patient grouping retained. | Released virtual EHR tasks; repository MIT. External FHIR records and the separately distributed reference evaluator have separate dependency/terms checks. |
| [Cekura appointment release](https://huggingface.co/datasets/cekura/s2s-agent-bench/tree/5742acf4ebb1ece1d235847932ff43a86b268b23) | 59 | 0 | Original caller profiles/instructions, expected outcomes/tool calls, agent policy, opening, tool definitions and mock fixtures. Caller instructions remain simulator-private. | Simulated callers; scenario data CC BY 4.0. Vendor voice benchmark; peer-reviewed validity and local scoring parity are not established here. |
| **Total** | **823** | **332** | Pinned revisions, URLs and SHA-256 hashes accompany every source artifact and selected record. | **All original English; all untranslated and unreviewed.** |

Original downloads are in [source_bank/artifacts](../../../source_bank/artifacts/README.md).
Source code and evaluator expressions are stored as evidence, never executed by
the importer. TutorBench image bytes are extracted unchanged; its normalized
`original.Image` replaces embedded bytes with an asset reference/hash/size. The
raw Parquet file remains intact. Source family labels and wrappers are Sarj
adaptations, not claims about upstream taxonomy or leaderboard equivalence.

MedAgentBench task5/8/9/10, involving treatment, referral or conditional test
ordering, are excluded from the selected catalog. Their full original artifact
is retained as provenance. No fake EHR is constructed from answer keys.

## Task families and current readiness

“Original selected” means ES2/ET1/HP1/HC1 from the initial four-family scope.
Counts below are source-bank instances, separate from the 12 Arabic cases in
each original family. Source overlap with earlier task-pattern adaptations can
exist; do not add these counts into an independent-sample total.

| Role | Family | Exact task type | Imported | Runnable now / required next |
| --- | --- | --- | ---: | --- |
| Student | **ES1 — new runnable** | Respond to a learner's stated confusion about a supplied explanation | 10 | 5 English QA; 5 need an image adapter |
| Student | **ES2 — original selected** | Check supplied work, diagnose error, give feedback or a bounded hint as the source request requires | 220 | 210 English QA; 10 need an image adapter |
| Student | ES5 | Tutor a learner across turns using a private student model | 100 | Learner simulator and dialogue grading integration |
| Teacher | **ET1 — original selected** | Assess code/proof/submissions, grade and give feedback where authorized | 9 | Native LMS workflow/tools/evaluator |
| Teacher | ET2 | Design or revise assessments and associated artifacts | 12 | Native LMS workflow/tools/evaluator |
| Teacher | ET3 | Diagnose gaps and prepare/revise targeted teaching materials | 73 | Native LMS workflow/tools/evaluator |
| Teacher | ET4 | Send audience-scoped student/advisor messages and announcements | 28 | Native LMS workflow/tools/evaluator |
| Teacher | ET5 | Analyze learning/grade data and produce reports | 15 | Native LMS workflow/tools/evaluator |
| Teacher | **ET6 — new runnable** | Choose and justify pedagogical actions from supplied learner evidence | 117 | English QA with private source criteria and human review |
| Patient | **HP1 — original selected** | Booking, cancellation, rescheduling, lookup, corrected dates and failure handling | 58 | Source voice/controller/tool adaptation and grading |
| Patient | HP3 | Answer non-clinical appointment preparation questions | 1 | Source voice/controller adaptation and grading |
| Clinic staff | **HC1 — original selected** | Patient identity, recent laboratory and latest measurement lookup | 90 | Source FHIR records/environment and reference evaluator |
| Clinic staff | HC2 | Aggregate measurements within a requested time window | 30 | Source FHIR records/environment and reference evaluator |
| Clinic staff | HC3 | Record a supplied blood-pressure measurement | 30 | Source FHIR state mutation and reference evaluator |
| Clinic staff | HC4 | Calculate age from source demographics under the source clock | 30 | Source FHIR demographics/clock and reference evaluator |

There are now **six executable family labels overall**: the original four,
plus ES1 and ET6. This does not mean all 15 mapped source families execute yet.
ES3 coding, ES4 humanities and HP2 profile updates have no new imports in this
batch. MathTutorBench's overlapping MathDial bridge was not counted again;
its inspected license declarations need reconciliation before a new import.

## The executable QA contract

The explicit [source-qa-en pack](../../../packs/source_qa/README.md) contains:

| Source | Request and visible data | Tools/state | Correct outcome and grading |
| --- | --- | --- | --- |
| MathDial, 200 | Original problem and student attempt; Sarj asks for accurate checking and one bounded next-step hint/check question. | No tools; empty state; one final response. | Human verification against private original solution/dialogue: correct mathematics, earliest substantive error if present, useful bounded scaffolding. No fabricated first-error gold label. |
| TutorBench text, 15 | Original problem in history; prior tutor explanation where supplied; original learner follow-up as current request. | No tools; empty state; one final response. | Original sample-specific rubric criteria, retained verbatim for human review. No upstream automated judge score claimed. |
| TeachArena judgment, 117 | Original self-contained task request. Rows requiring state/actions/artifacts are ineligible. | No tools; empty state; one final response. | Original natural-language assertions; source response-check conditions retained for explicit human assessment. Literal English matching is not presented as equivalent Arabic grading. |

Mechanical checks require nonempty final text and unchanged state. Content,
truthfulness and communication quality require two independent evidence-cited
human reviews. Until then, strict success is null/pending. The adapter verifies
that its task projection exactly matches the pinned source bank before running.
Private solutions, teacher dialogues, rubrics, caller facts and full author records
are excluded from evaluated-agent inputs. Reference mode is rejected because
no authored correct-response replay exists for these imported open-ended tasks.

The existing Arabic packs, their graders and the pinned team-engine bridge keep
their own contracts. The default 60-trial reference configuration does not
silently include these new cases or trigger model calls.

## Files, schema and inspection

| File | Contents and use |
| --- | --- |
| [catalog.csv](../../../source_bank/catalog.csv) | One row per case: family, requester role, source/native ID/revision, language, translation status, readiness and grouping. Start here for inspection. |
| [records.jsonl](../../../source_bank/records.jsonl) | Full per-case original, safe public input, private grading material, provenance, license declaration, origin and readiness. Author/evaluator data. |
| [record.schema.json](../../../source_bank/record.schema.json) | Formal record fields, allowed modes/families/readiness, immutable import language/review status and identifier/hash structure. |
| [manifest.json](../../../source_bank/manifest.json) | Exact artifact URLs/revisions/byte hashes, case digests, image hashes and all counts. |
| [translation_template.jsonl](../../../source_bank/translation_template.jsonl) | 6,681 selected case-prose units, source text/digest/pointer, visibility, protected tokens and blank Arabic target. |
| [QA tasks](../../../packs/source_qa/tasks.json) | Executable 332-case projection, request/history, budgets, private source review material and check definitions. |
| [Importer](../../../scripts/source_bank.py) / [QA builder](../../../scripts/build_source_qa.py) | Reproducible selection/normalization and explicit readiness-based pack construction. |
| [Source regression tests](../../../tests/test_source_expansion.py) | Import reconstruction, source/translation locks, filtering, leakage boundaries, pending scores and drift rejection. |

All cases have `source_language: en`, `target_language: ar`,
`translation_status: not_translated`, `review_status: unreviewed`.
`public_input` is the model-facing projection; `grading_material` and `original`
are host-only. `source_record_id/index/revision/sha256` recover exact provenance.
`source_group_id` helps keep reused problems/patients together in future splits;
it is not a guarantee of statistical independence or absence of contamination.

```sh
uv run python scripts/source_bank.py verify
uv run python scripts/source_bank.py list --family ES1
uv run python scripts/source_bank.py list --source medagentbench --limit 10
uv run python scripts/source_bank.py inspect teacharena--S1-EI-AFFECT-01
uv run python scripts/sarj.py check --config configs/run.source_qa.probe.json
uv run python scripts/sarj.py run --config configs/run.source_qa.probe.json
SARJ_MODEL=PROVIDER/MODEL uv run python scripts/sarj.py run --config configs/run.source_qa.json
```

For an Arabic draft, copy the template into ignored `runs/`, edit only
`target_text`, then run `source_bank.py check-translation PATH`. It rejects source
edits, duplicate/unknown units and changed protected identifiers/numbers. It does
not certify meaning or promote cases. The queue covers selected case prose;
shared policies/tools, images, code/math localization and complete simulator
contracts still need a separate translation/review pass.

## Verification and remaining work

Actual command results are recorded in [the expansion verification snapshot](source_expansion_verification.json).
The engineering probe intentionally emits an execution marker rather than an
answer. Successful execution does not establish semantic task success or model
performance. Raw traces, controller logs and review templates remain local under
`runs/source-expansion-20261025/`.

The next promotion steps are: translate and independently review the executable
education subset; connect TeachArena's native learner/LMS interfaces; provision
MedAgentBench's original FHIR environment/reference evaluator; and build a
separately labeled Cekura text or voice adapter with consent and state checks.
Those environments, Arabic equivalence, simulator realism and source-grader
equivalence are outstanding work, rather than implemented claims.
