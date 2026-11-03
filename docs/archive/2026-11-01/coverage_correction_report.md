# Coverage correction: expand first, then remove excess

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

25 October 2026. Local work on `sarj-development`; no push.

The earlier 823-record import followed source availability and left the runnable
English set dominated by ES2. This correction adds suitable sources for the thin
task types before curation. **The selected development set now has 2,199 English
cases across 22 functional families: 1,345 executable QA cases and 854 staged
cases.** The original 48 Arabic cases remain separate.

The retained pool has 18,799 records, including related questions and sample/full
release overlap. It is an inspectable source pool, not 18,799 independent trials.
The active source-QA configurations now select the curated pack; the former
332-case QA pack has explicit reserve configurations.

## Current distribution

These counts are selected cases, not target quotas. “Staged” means that code,
images, a learner simulator or the source workflow environment still needs an
adapter. None of those cases is silently converted into a response-only task.

| Family | Task | Selected | Runnable QA | Staged |
| --- | --- | ---: | ---: | ---: |
| ES1 | Grounded and adaptive explanations | 172 | 138 | 34 |
| ES2 | Work checking, feedback and hints | 172 | 113 | 59 |
| ES3 | Programming tasks | 164 | 0 | 164 |
| ES4 | Source-grounded humanities inquiry | 172 | 172 | 0 |
| ES5 | Multi-turn tutoring | 100 | 0 | 100 |
| ES6 | Language conversation practice | 83 | 83 | 0 |
| ES7 | Learner motivation and emotional support | 84 | 84 | 0 |
| ET1 | Assessment and feedback | 172 | 163 | 9 |
| ET2 | Assessment design | 87 | 75 | 12 |
| ET3 | Course, lesson and activity planning | 172 | 113 | 59 |
| ET4 | Classroom communication | 112 | 84 | 28 |
| ET5 | Progress analysis and reporting | 88 | 73 | 15 |
| ET6 | Pedagogical judgment and teacher development | 172 | 172 | 0 |
| HP1 | Appointment workflows | 58 | 0 | 58 |
| HP3 | Service guidance and appointment preparation | 76 | 75 | 1 |
| HC1 | Identity and recorded-value lookup | 90 | 0 | 90 |
| HC2 | Time-windowed aggregation | 30 | 0 | 30 |
| HC3 | Record supplied measurements | 30 | 0 | 30 |
| HC4 | Demographic calculation | 30 | 0 | 30 |
| HC5 | Prior authorization administration | 60 | 0 | 60 |
| HC6 | Appeals and denial administration | 60 | 0 | 60 |
| HC7 | DME order administration | 15 | 0 | 15 |
| **Total** | | **2,199** | **1,345** | **854** |

The executable English families range from **73 to 172 cases**, rather than the
previous 5/210/117 split. The largest family is now about **12.8%** of the English
QA selection, compared with ES2's earlier **63.3%**. Healthcare workflow execution
still requires its native environments: the runnable English set contains 1,270
education cases and 75 patient-guidance cases. These are not claims of equal
role/domain coverage or a completed healthcare environment integration.

ES6 and ES7 reuse Oxford's language exchange and learner social-emotional support
competencies. Their source evaluation is single-turn; this adapter measures the
requested reply, not multi-turn learning improvement. Native competency IDs are
retained. Oxford requester roles are functional Sarj mappings requiring context
review, rather than source-authored role labels.

## What was acquired and reused

| Source | Records retained in the pool | Selected | What the source actually supplies |
| --- | ---: | ---: | --- |
| [Oxford L2-Bench](https://huggingface.co/datasets/OUP/l2-bench) / [paper](https://arxiv.org/abs/2607.08842) | 1,000 | 720 | Expert task prompts, role/context, reference answers, weighted task/competency/universal rubrics, and supporting resources. All 319 downloaded files are hash-checked; 202 resource references are used by the original tasks. Access now works. |
| [Official full TutorBench](https://huggingface.co/datasets/ScaleAI/TutorBench/tree/c70d2311cdca7129cab9376ba22eaa97c3cff3d7) / [paper](https://arxiv.org/abs/2510.02663) | 1,473 | 188 | Six-subject explanation, work-assessment and hint tasks with expert rubrics. This corrects the earlier sample-only view: 30 was the inspected sample size, while this pinned official full release has 1,473 rows. The paper reports 1,490; those counts are not conflated. |
| [TutorEval](https://huggingface.co/datasets/princeton-nlp/TutorEval/tree/aafd8c96c506f11755c005842c893677b76f20ca) / [paper](https://arxiv.org/abs/2402.11111) | 834 | 60 | Expert-written learner questions, textbook chapters, grading key points, domain/difficulty and misleading-question flags. |
| [SemEval student response analysis](https://aclanthology.org/S13-2045/) / [archive](https://platform.k12-ai-infrastructure.org/datasets/11/semeval/version/11/download/options/) | 7,093 | 62 | Original three-way test labels and student/reference answers. References are grouped together rather than multiplying student rows by every reference. Cases needing experimental/visual context review stay in reserve. |
| [SQuAD 2.0](https://rajpurkar.github.io/SQuAD-explorer/) / [paper](https://arxiv.org/abs/1806.03822) | 7,201 | 172 | Human-authored questions from 21 explicitly selected humanities/social/geography article topics, source passages, answer spans and unanswerable labels. This measures grounded reading, not tutoring efficacy. |
| [HumanEval](https://github.com/openai/human-eval/tree/b9453e8f1865df0a0057a1383767caa400acfbcf) / [paper](https://arxiv.org/abs/2107.03374) | 164 | 164 | Hand-written Python problems, canonical solutions and tests. They remain staged pending a safe code executor; no arbitrary solution code was run. |
| [HealthAdminBench](https://github.com/som-shahlab/health-admin-bench/tree/b88844c8c3e42af717742d795b2c100e646b9b2b) / [paper](https://arxiv.org/abs/2604.09937) | 135 | 135 | All 60 prior-authorization, 60 appeals/denials and 15 DME workflows, source verifiers and relevant synthetic portal fixture code. Native GUI execution remains outstanding. |
| [England patient service guidance](https://www.nhs.uk/nhs-app/help/) / [terms](https://www.nhs.uk/our-policies/terms-and-conditions/) | 76 sections | 75 | Dated authoritative appointment, records-access, profile, privacy and hospital-visit guidance. These are newly wrapped source-grounded Sarj QA adaptations, not NHS-authored benchmark instances. One navigation-only section is excluded. |
| Existing MathDial, TeachArena, MedAgentBench, Cekura and sample TutorBench sources | 823 | 623 | Original pinned cases remain available. Sample/full TutorBench duplicates are reserved in favor of the official full source identity. |

The England guidance adaptation follows the source-grounded question/evidence
approach exemplified by SQuAD, using new human review criteria. It introduces no
new patient database or fictitious clinical measurements. Source jurisdiction and
snapshot date remain explicit; translating the text does not make it local
healthcare policy. **Contains public sector information licensed under the Open
Government Licence v3.0.** No NHS endorsement of the adaptation is claimed.

## How excess was removed

The process is deterministic and uses no model-performance results:

1. Acquire the source cases, keys, criteria, context and required resources first.
2. Keep cases needing unresolved context review out of the selection. Reserve
   2,417 experimental/visual-context cases and one navigation-only guidance section.
3. Remove 345 duplicate source identities or identical public-task/grading pairs.
   Different caller permissions, private facts and starting states remain distinct.
4. Calculate the median supported-family source-group count after enrichment.
   Twice that median gives the current **172-case outlier ceiling**. Families below
   it retain their available coverage; the smallest family does not set everyone's size.
5. Within oversized families, retain native task types, source diversity, subjects,
   difficulty, learner context, label classes and edge cases using deterministic
   coverage selection. Limit repeated question/chapter instances where appropriate;
   preserve distinct workflow/conversation scenarios. Put the remaining 13,827
   excess/repeated-problem cases in reserve.

A final annotation audit also quarantines **10 records in three groups** whose
identical public inputs have conflicting native labels. They were already outside
the selected set; the explicit guard preserves every selected input/hash unchanged.
No original label was silently repaired.

The resulting reserve has **16,600** entries with reasons. Original source
archives remain intact. The ceiling is an operational development heuristic,
not a statistical power calculation or proof that these are optimal proportions.
It is recorded before real model evaluation so subsequent selection changes can
be audited rather than chosen to improve scores.

## Execution and grading

Only source-complete text QA enters the executable pack. Source prompts, source
role/context and required resources are preserved. Image, dialogue, code-execution,
FHIR, LMS and GUI tasks retain their actual dependencies.

- **SemEval:** compare the returned three-way label with the original annotation;
  feedback and communication still require human review.
- **SQuAD:** retain native answerability, normalized exact match and token F1.
  Require abstention for unsupported questions; human communication review stays separate.
- **Oxford:** preserve positive and negative criterion weights. A source penalty
  is charged when its prohibited condition occurs. Weighted points remain null
  until independent human decisions are complete. No source automated-judge
  leaderboard equivalence is claimed.
- **Other open-ended cases:** retain original key points/rubrics or explicitly new
  source-grounded adaptation criteria. Nonempty output alone never certifies success.

Answer keys, gold spans/labels, reference answers intended for graders, original
rubrics and curation features remain private. Reference answers intentionally
provided to a teacher as a grading key are part of that task's public input.
No new source case has been translated or independently validated for Sarj.
For language-learning cases, future Arabic localization must distinguish the
interface/feedback language from the language being taught; English learning
examples, machine codes, mathematical expressions and grading contracts need
explicit preservation or reviewed localization.

## Inspection, reconstruction and use

Start with [the selected index](../../../coverage/index.csv),
[the selection manifest](../../../coverage/manifest.json), and
[the formal record schema](../../../coverage/record.schema.json). These are metadata
files; Oxford examples, answers, rubrics and source canaries remain out of Git.
Full originals/public inputs/private grading material are in local
`runs/coverage-curated/pool.jsonl`; the selected subset is `selected.jsonl` beside it.
Use `inspect` with an ID from the index to read an exact author/evaluator record.

```sh
uv sync --locked --extra source-import
# Needed only when source caches are missing; Oxford requires existing access/HF_TOKEN.
uv run python scripts/fetch_coverage_sources.py
uv run --extra source-import python scripts/coverage_corpus.py build
uv run python scripts/build_coverage_pack.py
uv run python scripts/coverage_corpus.py verify
uv run python scripts/coverage_corpus.py inspect l2bench--3
uv run python scripts/sarj.py check --config configs/run.source_qa.probe.json
uv run python scripts/sarj.py run --config configs/run.source_qa.probe.json
SARJ_MODEL=PROVIDER/MODEL uv run python scripts/sarj.py run --config configs/run.source_qa.json
```

The `run.coverage*` configurations are equivalent explicit names. The former
332-case population is retained under `run.source_qa.reserve*`. The default
`run.all.json` remains the separate original 60-trial reference regression.
Never put provider tokens in command arguments or Git files. Cached verification
and execution require no source credentials; source restoration strips credentials
on cross-host redirects and only sends the HF token to the Oxford source path.

The full TutorBench projection downloads only text columns, about 2.8 MB of
verified byte ranges from the two large Parquet shards. Embedded image bytes are
not downloaded, and image cases stay staged. The row hashes cover the retained
text projection; upstream full-file hashes are declarations, not independently
verified full-image-shard hashes. Reconstructing this text projection was run
again and produced the same 1,473 rows and digest.

Oxford's access/contamination conditions are preserved. Full TutorBench and
TutorEval blanket redistribution terms were not established, so their text
projections/chapters stay local pending that review. Public SemEval, SQuAD,
HumanEval, HealthAdminBench and guidance terms/attributions are recorded in
[the retained artifact guide](../../../coverage/artifacts/README.md).

Actual verification results are in [the verification snapshot](coverage_verification.json).
Execution-probe failures against native labels/spans are expected from deliberate
nonanswers and are separated from harness/evaluator failures. The probe makes no
model-performance claim. Arabic translation, role mapping, source-grader transfer,
content validity and the staged workflow environments remain outstanding work.
