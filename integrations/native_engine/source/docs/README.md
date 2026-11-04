# Design notes and pilot evidence

| File or folder | What to read it for |
| --- | --- |
| [government/README.md](government/README.md) | Three source-backed government development workflows, source evidence and actual API pilot reports. |
| [project-context.md](project-context.md) | Current implementation, final run locations, known issues and next steps. |
| [curation_plan.json](curation_plan.json) | 100-task-per-domain coverage, 19 new batches and versioned chat review workflow. |
| [B02 reviewed content](../curation/batch_02/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B03 reviewed content](../curation/batch_03/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B04 reviewed content](../curation/batch_04/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B05 reviewed content](../curation/batch_05/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B06 reviewed content](../curation/batch_06/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B07 reviewed content](../curation/batch_07/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B08 reviewed content](../curation/batch_08/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B09 reviewed content](../curation/batch_09/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B10 reviewed content](../curation/batch_10/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B11 reviewed content](../curation/batch_11/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B12 reviewed content](../curation/batch_12/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B13 reviewed content](../curation/batch_13/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B14 reviewed content](../curation/batch_14/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B15 reviewed content](../curation/batch_15/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B16 reviewed content](../curation/batch_16/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B17 reviewed content](../curation/batch_17/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B18 reviewed content](../curation/batch_18/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B19 reviewed content](../curation/batch_19/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [B20 reviewed content](../curation/batch_20/README.md) | Ten owner-reviewed candidates; integration/tests pending. |
| [Experiment guide](../experiments/README.md) | The exact final Qwen, ALLaM and OpenAI API runner packages and their interface differences. |
| [Colab instructions](../experiments/colab/README.md) | Set up, run and export the preserved packages. |
| [Final pilot evidence](../runs/pilot_2026_10_25/README.md) | Recorded model runs and separately identified assistant-led audits. |
| [reports/](reports/) | Final PDF summaries and the complete commercial tool-loop example. |
| [authoring.md](authoring.md) | Construct samples across domains, tracks, task types and abilities. |
| [evaluation.md](evaluation.md) | Utility, Quality, Efficiency, Safety and Robustness; strict success stays separate. |
| [benchmark_basis.md](benchmark_basis.md) | Design lessons and links from the ten reviewed benchmarks. |
| [task_reviews.json](task_reviews.json) | Project-owner approvals of specific content/phrasing packets and file versions. |
| [batch_readiness.json](batch_readiness.json) | Recorded readiness milestones and remaining implementation/review work. |
| [batch_01.md](batch_01.md) / [batch_01.json](batch_01.json) | The first ten scenarios and their authoring, review and integration history. |
| [interpreter_extension.md](interpreter_extension.md) | Lightweight interpretation for all ten tasks and Arabic development tests. |
| [user_simulator.md](user_simulator.md) | Fixed facts, disclosure rules, consent and optional semantic interpretation. |

Ten `0.5-draft` development scenarios implement tools, resettable state, events,
controlled hybrid users and evaluation checks: five Islamic services and five
commercial customer-support tasks. Three additional government development tasks are integrated from `government-domain`; their independent review remains pending. Education and healthcare under this native source tree remain `0.4-draft` examples; the repository root has separate runnable paired packs. The target for the two implemented domains is
**100 base tasks each, 200 total**; dialect variants do not increase that count.

The final pilot preserves **40 task attempts across four models** on the original
MSA tasks. The exact packages contain identical frozen benchmark snapshots.
Software tests verify implementation behavior; they do not establish model task
success. Assistant-led audits of the outputs remain separate from canonical
evaluations and independent human review. There is no measured full-task dialect
Robustness result or calibrated Quality grading yet.

The [current context](project-context.md) identifies remaining controller/consent
ambiguities and ALLaM context limits. Resolve these under a newly declared
condition before expanding the task set. Preserve the original runs as evidence.

Source permissions and independent review remain release requirements. The
Islamic guide is a short frozen paraphrase with [documented reuse limitations](../domains/islamic/source_notes.json).
These publicly explained `dev` scenarios must not become untouched hidden tests.

[200-task distribution figures and source inventory](reports/dataset_200_2026-11-01/report.html): all 200 base tasks have owner content approval; the report separates this from runtime readiness.
