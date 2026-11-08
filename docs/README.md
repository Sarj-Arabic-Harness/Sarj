# Design notes

| File | What to read it for |
| --- | --- |
| [authoring.md](authoring.md) | Construct and review samples across domains, types and abilities; define five axes and matched dialect variants. |
| [evaluation.md](evaluation.md) | Separate Utility, Quality, Efficiency, Safety and Robustness from strict task success; apply the three-part Quality rubric. |
| [benchmark_basis.md](benchmark_basis.md) | Trace the design recommendations to the ten reviewed benchmarks. |
| [task_reviews.json](task_reviews.json) | Record human approval of specific chat review packets, their scope and file versions; separate these from model-run grading. |
| [batch_readiness.json](batch_readiness.json) | Read the current implementation gaps and proposed ten-task batch/model-pilot workflow, with local evidence. |
| [batch_01.md](batch_01.md) | Follow the agreed eight-new-task authoring, combined chat review, and later integration/testing sequence. |
| [batch_01.json](batch_01.json) | Find the first ten scenarios and their separate content-review, integration and test statuses. |
| [interpreter_extension.md](interpreter_extension.md) | Use the optional lightweight interpreter across all ten tasks and understand the Arabic development tests. |
| [government/README.md](government/README.md) | One hundred source-backed government tasks across eight countries, resource/environment documentation, evaluation and frozen model evidence. |

These documents describe the shared design and authoring contract. Ten Islamic/commercial development scenarios and100 government development tasks are executable on this branch. Government tasks use actual retained sources, with local preparation, scheduled corrections or recovery where required. Independent source/Arabic review and model semantic grading remain pending. See [runtime](../runtime/README.md), [evaluation](../evaluation/README.md) and the [government catalog](government/tasks.md). Prepared software runs are not model evaluations or human task approvals.

The template and executable tasks use `0.5-draft`. Education, healthcare and the old unregistered fictional government domain-level example remain `0.4-draft` here. The original Islamic/commercial scenarios use fixed fact/consent controllers with optional live interpretation; see [simulator design](user_simulator.md). Government tasks include scheduled updates, finite clarification replies and selected fresh-session handoffs; none uses a model-driven user simulator. See the current capability audit for exact counts. The shared [Quality rubric](../evaluation/quality_rubric.json) and semantic checks require human review; tool-language pairs and interpreter tests alone do not provide an agent dialect Robustness score.

The Islamic guide is a short frozen source paraphrase with [reuse and review limitations](../domains/islamic/source_notes.json). Both executable examples belong to `dev` and must not become an untouched hidden test set.

[Arabic user simulation](user_simulator.md) explains the hybrid interpreter, fixed rules and development tests.

This is the government development branch layout. Main now has a separate shared runtime/intake and imported native engine. See [the government integration assessment](government/main_integration_plan.md) before preparing a merge.
