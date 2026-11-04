# Shared runtime

Start with [the 500-case benchmark](../docs/BENCHMARK.md) and
[implemented architecture](../docs/RUNTIME_AND_BENCHMARKS.md).

| Module | Owns |
| --- | --- |
| `paths.py` | Current benchmark registry and explicit archived config paths |
| `experiments.py` | Selection, capability preflight, repetitions and provenance |
| `lifecycle.py`, `contracts.py` | One outer trial loop and backend-neutral interfaces |
| `runner.py` | Local sessions, schema validation, isolated state and dispatch |
| `adapters.py`, `native_tools.py` | Provider/command adapters and strict action decoding |
| `tool_contracts.py` | Source-preserving public tool schemas, receipts and errors |
| `packs.py` | Trusted registration and canonical task execution identities |
| `simulators.py`, `learners.py` | Optional controlled users and authored transitions |
| `hosted_budget.py` | Explicitly priced shared API spending guard |

Local and native sessions retain their own permission, state, trace and grading
contracts behind the shared loop. Only public inputs reach agents. A fresh session
resets state; rejected actions and potentially committed writes are never repaired
or replayed to manufacture success. Native code stays isolated in its worker.

QA, conversation fixtures and stateful workflows use the same lifecycle. Actual
semantic validity, learner realism and pair equivalence still need human review.
The [previous runtime notes](../docs/archive/2026-11-01/runtime.before.md) remain
historical authoring guidance, not the current capability inventory.

## Benchmark intake

`benchmark_intake.py` supplies one development-intake contract around existing pack validation, sessions, graders and `run_experiment`. It records source/case/pair identity, authored controls and hash-bound receipts. Opt-in registration never edits the default registry or native curation. See [the author workflow](../docs/BENCHMARK_ADDING.md).
