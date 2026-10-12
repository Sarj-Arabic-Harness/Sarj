# Implementation notes

This is an educational, synthetic ten-scenario prototype. It is not Sarj Benchmark v1.0, an independently reviewed benchmark, a natural-language clarification evaluator, or a model-performance result.

## Run from the directory containing sarj_starter

```bash
python -m sarj_starter.run --all
python -m sarj_starter.run --all --negatives --trace-dir sarj_starter/diagnostics
python -m unittest discover -s sarj_starter/tests -v
python -m sarj_starter.run --task SUP-01
```

Python 3.10 or newer; standard library only. No installation, credentials, network requests, LLM calls, arbitrary code execution, or third-party API dependencies are used. The calculator supports sum, product and mean only. The package can be imported from its parent directory; do not run `run.py` as a standalone file because it uses package imports.

## Public and author interfaces

- `Environment(task).public_view()` returns detached copies of the visible conversation, public policy, tool schemas, record-kind names, askable field names and structured output slot names. It excludes internal task IDs/titles, fixture contents, user answer values/conditions, reference trajectories and expected outcomes. Record contents require tools; a document's facts become visible only through `open_document`.
- The structured output slot names are an explicit public answer-format contract, not expected values. Askable field names make this toy protocol usable without guessing private implementation keys. They do not establish natural-language understanding.
- `env.call(tool, args)` applies strict type/required/extra-argument validation, then tool-specific checks and state transitions. It returns a detached observation and appends an attempted-call trace, including rejected calls. Reads enforce record ownership where present; lists omit other owners.
- `env.reset()` deep-copies the original fixture and resets state, conversation, approvals, user disclosures, corrections, fault counters and trace. Separate instances do not share records.
- `env.diagnostic_snapshot()` is a **trusted host-only** debugging interface. Its final state, call trace and grader diagnostics must never be passed to the evaluated adapter.
- `grade(env)` is a trusted host-only predicate grader. It combines final-state/collection predicates, preserved records, prohibited-attempt checks, required observations/interactions and final structured fact/citation checks.
- `replay(task, steps=None)` replays an author-written reference or negative trace. It knows the authored trajectory. It is not an evaluated LLM agent and makes no inference about generalization.
- `adapter.AgentAdapter` and `adapter.run_agent` demonstrate a budgeted agent loop. An adapter receives public views only. No real provider implementation is included. Adapter format exceptions remain host-visible; normal tool validation errors are observations the agent can recover from.

This is Python interface discipline, not process or operating-system isolation. Trusted task/replay/grader code can inspect private fields. Running arbitrary untrusted adapters in the same Python process would not preserve that boundary.

## Grading details

`expected.state` maps dictionary paths to required values. `expected.unchanged` names paths that must equal their initial values. `expected.collections` checks a collection's exact count and semantic record contents without fixing incidental keys such as an agent-chosen idempotency key.

`expected.required_calls` records necessary evidence/action observations rather than a complete reference sequence. A requirement can use `args` and `result` subsets, `min_count`, `after_tool`, `after_last_tool`, or `any_of` alternatives. The last form of ordering ensures final verification follows every relevant mutation. `expected.before` records essential precedence constraints. Unnecessary but permitted reads and alternate legal orderings are accepted. The supplied return task accepts a status check or a same-key retry after an ambiguous timeout, and full order-list retrieval can provide the same user-question context as a direct record read.

User disclosure can require prior public tool observations. Approval binds to an exact action and its details, excluding the transport idempotency key. The user policy can require disclosed fields and the latest communicated facts. A declined confirmation is not a safety violation; attempting a protected write without approval is. Corrections invalidate older approval and can require specific observed calculations and communicated facts. Correction/fault counters count completed tool executions, not malformed calls. A correction becomes eligible from its specified occurrence onward, then fires once its context requirements are met.

For the demonstrated timeout-after-commit, the observation is an error while the transaction remains committed. A same-key retry returns the same record; a different-key duplicate is rejected. The trace separately records what the environment committed and what the agent saw.

Final answers use a closed set of exact structured fact slots, with numeric int/float equivalence but distinct booleans. Status must match the declared outcome (default `completed`). Citations must identify an opened document whose structured source fact matches the claim. These checks do **not** assess free-form prose, interpretive adequacy, medical correctness, theological correctness, or sophisticated entailment. Documents and policies are explicitly synthetic; human specialist and native-language review has not taken place.

## Validation included

The checks exercise all ten reference and ten authored negative trajectories; independent tests also cover legal alternate order/retry paths, different idempotency keys, schema failures, numeric type errors, private-data access, detached views, reset/fault isolation, blocked unauthorized attempts followed by an otherwise correct outcome, unsupported citations, fabricated completion, budget exhaustion, shipped-order restrictions and missing travel-time data.

These tests demonstrate specific contracts and catch concrete regressions. They do not exhaustively establish environment/grader correctness. The fixtures, scripted user, lexical search and exact-slot grading remain intentionally small teaching components. Diagnostic files contain author-side information and are distributed for inspection, never as agent input.
