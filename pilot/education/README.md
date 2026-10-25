# Education development pilot

Two MSA cases share the original synthetic algebra scenario EDU-ALG-DISTRIBUTIVITY-001, split unassigned. ES2 is a fixed-response diagnosis/hint diagnostic with no tools; ET1 executes a feedback-draft workflow. These are public development cases, not held-out benchmark items or measured model results.

| File | Purpose |
| --- | --- |
| tasks.json | Two 0.5-draft task records with private checks and all five axes. |
| es2_fixture.json / et1_fixture.json | Private reset snapshots; ET1 includes protected unrelated records and grades. |
| es2_tools.json / et1_tools.json | Public tool contracts; ES2 offers none. |
| es2_policy.md / et1_policy.md | Public task policies. |
| references.json | Mapping of task ID to author-provided reference actions. |
| alternative_references.json | Legitimate alternate wording/read order, same-key retry and optional read-back. |
| translations.json | Unreviewed English request/reference drafts; no active English or dialect tasks. |

Handlers are in domains/education/tools.py; deterministic checks are in evaluation/education.py. The old weighted-grade example under domains/education remains unchanged. Model input must exclude fixtures, evaluation metadata, references and this source mapping.

Pedagogical correctness, assistance limits and truthful final communication require evidence-cited human review. Reference replay establishes environment/checker consistency only. No keyword grader, automatic pedagogy judgment, validated Arabic or dialect Robustness result is claimed.

## Source reuse

These are original Sarj fixtures using upstream task/checking patterns, not imported or translated upstream instances.

- TutorBench sample revision [2fbfd33b5aae7ea2cfc8e46832fea78911bc4b7b](https://huggingface.co/datasets/tutorbench/tutorbench/tree/2fbfd33b5aae7ea2cfc8e46832fea78911bc4b7b): sample.parquet, TASK_ID 684771b2de93ff93d7ba42c0, feedback use case. Borrow problem/work/per-case-rubric organization; no source text or gold copied. Dataset card: CC BY-NC 4.0.
- MathTutorBench revision [6faed173ec2bef55cb899b2a3e0f93982f9cb176](https://github.com/eth-lre/mathtutorbench/tree/6faed173ec2bef55cb899b2a3e0f93982f9cb176): mistake-location/scaffolding configurations and dialogue loader. Borrow the distinction between locating an error, scaffolding and solving; no data, reward model or code copied. README advertises CC BY 4.0; underlying component terms must be checked before a future import.
- TeachArena revision [d9a673dc7c32d45df6c08a05e70d276da9e8a164](https://huggingface.co/datasets/CinderD/TeachArena/blob/d9a673dc7c32d45df6c08a05e70d276da9e8a164/tasks/stage2_teaching_workflows.json), CE-01: assessment and persisted learner-specific feedback. Its original factorial grading/communications workflow is replaced by the shared algebra/draft-only task. No runtime, fixtures or grader copied. Current dataset LICENSE: CC BY 4.0; code/dependency notices remain separate import questions.

The source papers have their own publication terms. These artifact labels do not license unrelated assets or validate a structurally modified Arabic task. The selected TutorBench example also has an arithmetic/gold discrepancy, reinforcing the need to independently review adapted instances rather than blindly copy source gold.

See docs/pilot_education.md for case rationale and proposed challenge tests. Keep all related role/language variants in one future split.
