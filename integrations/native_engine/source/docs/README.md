# Design notes and pilot evidence

| File or folder | What to read it for |
| --- | --- |
| [government/README.md](government/README.md) | Three source-backed government development workflows, source evidence and actual API pilot reports. |
| [project-context.md](project-context.md) | Current implementation, final run locations, known issues and next steps. |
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
