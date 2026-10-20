# Run outputs

The future runner writes generated records here. Git ignores everything in this folder except this README. No sample model results are included.

Keep authored tasks separate from observed runs. One proposed trial record is:

```text
runs/<run_id>/<task_id>/<trial>/
  metadata.json       task/config digest, component versions, model/settings, seed
  trace.jsonl         ordered visible messages, tool attempts/results, events, commits
  initial_state.json  resolved starting snapshot
  final_state.json    actual final snapshot
  result.json         termination, final response, checks, ability results, success
  artifacts/         any outputs the task asked the agent to create
```

If these directories are intentionally committed in a future development fixture, add READMEs and scrub private data first. Ordinary generated run directories remain untracked.

Each trace entry should record sequence number, actor, kind, timestamp, payload, call/operation IDs and who could see it. Record attempted calls as well as successful calls, and the actual timing of user consent and corrections. Committed state changes must be distinguishable from a tool response reporting an error.

Record observable behavior, **not hidden chain of thought**. Keep sufficient data to reproduce grading: resolved task/resource digests, exact versions, initial/final state, final response, generated artifacts, and check evidence.

Each check result has a status (`pass`, `fail`, `error`) and evidence references to trace entries, state paths or response spans. Ability results distinguish `elicited_pass`, `elicited_fail`, and `not_elicited`. `task_success` is a boolean for scored trials and `null` for infrastructure/evaluator errors.

Aggregate reports must state attempted trials, scored trials, error records and retries. Never overwrite an unsuccessful attempt with a successful retry; link both records.
