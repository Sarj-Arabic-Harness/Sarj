# Four-model Arabic benchmark run, 24 November 2026

Each model ran the same 500 Arabic cases, with 100 each in education, healthcare, Islamic services, commercial support and government services. Each linked JSON is the original per-model `grade-run` output. Its `outcomes` object gives the overall counts and `by_domain` gives the same counts for each domain.

| Evaluated model and summary | Passed | Failed | Pending review | Unscored |
|---|---:|---:|---:|---:|
| [Qwen/Qwen3.8-27B](qwen.json) | 0 | 270 | 224 | 6 |
| [QCRI/Fanar-2-27B-Instruct](fanar.json) | 0 | 407 | 92 | 1 |
| [inception42/Jais-3-32B](jais.json) | 0 | 414 | 73 | 13 |
| [IFM/K2-Horizon-7B](k2.json) | 0 | 491 | 7 | 2 |
| **Total** | **0** | **1,582** | **396** | **22** |

[Download the trial-level CSV](trials.csv). It contains 2,000 rows from 2,059 recorded attempts. Within each model run, the selection takes the highest completed `attempt_index` for each `(pack_id, task_id, trial_index)`. All 22 infrastructure outcomes are included. The `model` value matches the JSON exactly, including the `vllm/` prefix. Use `run_id` to identify the selected attempt when combining exports. `termination` records how execution ended, while `outcome` records the grade. An agent can submit a final answer and still fail a required check. Human review remains pending for 396 trials.

**Configuration shared by all four runs.** The evaluated agents ran on vLLM. Education, healthcare, Islamic services and commercial support used the conversational user configured as `openai/gpt-5.4-mini-2026-03-17`. Government used the pack’s authored events and clarification tools. Its user interaction did not call an API model.

**Benchmark and grading revisions.** Execution used Sarj commit [34372044](https://github.com/Sarj-Arabic-Harness/Sarj/commit/343720447fe35034a2daa805e5faa6e8a4adced8) with a local checkpoint and resume patch to `runtime/experiments.py` (archived patch SHA-256 `963faf382efd68a6f68ba8066b70ef8c5db20b3701b6c1f54e3b12642b1deca9`). The four summaries were reproduced offline at grading commit [eb517818](https://github.com/Sarj-Arabic-Harness/Sarj/commit/eb51781801cf8ecdb747dd6b55ab222e98bf8128) with no submitted reviews. Each JSON includes its experiment ID, original summary digest and grading provenance.

The [private evidence exports](evidence/README.md) include 396 pending review packets, full evidence for all 1,582 failed trials and per-check diagnostics for all 2,000 trial IDs.
