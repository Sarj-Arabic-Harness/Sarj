# Local pilot report — 21 October 2026

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

The selected ES2, ET1, HP1 and HC1 cases now execute locally on
`sarj-development`, based on teammate Mohamad-HK22's `5d4dec0` evaluation update.
The Notion project and plan were rechecked read-only. Nothing was pushed or
written to Notion, and no model/provider or real clinic service was called.

| Case | Implemented behavior | Source idea |
| --- | --- | --- |
| ES2: student | Diagnose supplied incorrect work and give one bounded hint; response-only | [TutorBench](https://arxiv.org/html/2510.02663v1), [MathTutorBench](https://aclanthology.org/2025.emnlp-main.11/) |
| ET1: teacher | Read assignment/submission and persist one authorized feedback draft; preserve grades and publication state | [TeachArena CE-01](https://huggingface.co/datasets/CinderD/TeachArena/blob/d9a673dc7c32d45df6c08a05e70d276da9e8a164/tasks/stage2_teaching_workflows.json) |
| HP1: patient | Observe availability, receive scoped approval, book once and read back status | [PatientAgentBench appointment tools](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/src/patient_agent_bench/tools/appointment_tools.py) |
| HC1: clinic staff | Resolve name/DOB, retrieve latest final measurement, reject wrong-person/status/upload-time distractors | [MedAgentBench tasks](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/data/medagentbench/test_data_v2.json) |

These are original synthetic Sarj fixtures and method adaptations. No upstream
dataset rows, code or learned judge was imported. The installed off-the-shelf
component is locked `jsonschema` validation. The [source register](../../../pilot/sources.json)
records exact revisions, reuse boundaries, licenses and team alignment.

The shared runner resets state, exposes only permitted observations, enforces
schemas and budgets, logs attempts separately from commits, and saves private
snapshots and provenance. Grading follows the team's five axes without a blended
score. Two independent evidence-cited reviews resolve language/pedagogy/content
judgments; stale reviews and deterministic-check overrides are rejected.

Verification: **98 automated tests pass**, construction checks report zero
errors, and `git diff --check` passes. All four authored reference replays complete with every deterministic check
passing. Their overall success remains **pending review**, with no claimed model
performance or dialect Robustness result. Tests cover valid alternative paths,
idempotency, blocked unauthorized attempts, stale versions, evidence dependencies,
protected state, resets, malformed actions and missing measurements.

Translation preparation exports **56 text units** with draft English requests and
editable language fields. Structural checks freeze contracts; bilingual meaning
review is still required. English/dialect variants are not active tasks.

Next: independent Arabic/domain review, then a pinned model adapter and a frozen
comparison protocol. Four development cases do not establish domain coverage;
the broader [task inventory](task_inventory.md) remains available for expansion.

Run commands and review instructions: [pilot guide](../../../pilot/README.md).

Local verification artifacts are under `runs/pilot-final-20261021/`; the draft
translation pack is `runs/translation-final-20261021.json`. These generated
records remain ignored by Git and include private evaluator material.
