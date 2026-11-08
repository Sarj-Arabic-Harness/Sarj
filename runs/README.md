# Run outputs

For **Tasks91–100**, use the [requested rerun report](../docs/government/batch10_failed_reruns.md) and [construction pilots](../docs/government/batch10_live_pilot.md) for actual answers, all API attempts, saved artifacts and blank reviews.

[Tasks 31/33/37: six fresh trials](../docs/government/batch04_single_call_reruns.md) follow a provider tool-call repair; original trials remain separate.

For **government Tasks 31–40**, use the [current Bedrock pilot](../docs/government/batch04_live_pilot.md) for full actual outputs, exact calls and blank review templates. [Checksums](../docs/government/batch04_archive.json) preserve the frozen inputs, all attempts and the separate Task 32 correction. Task 21 and Task 30 Arabic validation remain deferred.

For **Tasks 23–30**, the [Bedrock pilot report](../docs/government/bedrock_tasks23_30_live_pilot.md) links all 16 selected conditions and every interrupted attempt. Task 30 AR remains infrastructure-blocked; full outputs and blank reviews are preserved for the other conditions.

For the latest **Task 22** evidence, use the [completion and review report](../docs/government/task22_completion.md). It preserves the fresh matched Bedrock pair, both saved stages, automatic failures and blank human reviews separately from older cohorts.

For **government Tasks 22–30**, start with the [pilot navigation](../docs/government/batch03_live_pilot.md) for full saved artifacts and exact calls. The [separate batch archive](../docs/government/batch03_archive.json) preserves 18 API trial records, 18 authored controls and validation. Two trials have normal finals; sixteen were blocked by exhausted API credit. The historical manifest below still covers Tasks 1–20.

The software and model pilots write fresh directories here. Git tracks this README and an explicit allowlist of government review directories; new directories and unrelated batch runs remain ignored. The [government review archive](../docs/government/review_archive.md) links government task experiments, the historical Task 1 pilot, exact API exchanges, input snapshots, software controls and research-source captures. Its [manifest](../docs/government/review_archive.json) and [verifier](../scripts/verify_government_review_archive.py) check the archived files without changing their original bytes.

Software outputs are distinct from live user-interpreter development outputs and actual evaluated-agent API episodes. The government archive contains source research, authored software controls, shared-runtime cross-domain regressions and actual agent API episodes, labelled by run type; preserving them does not create human grades or admit tasks to the benchmark. Failed software attempts remain alongside subsequent successful runs.

```text
runs/software-pilot-<UTC timestamp>/
  report.txt                 Short readable software-test report
  summary.json               Expected vs actual outcomes of the 11 test cases
  manifest.json              SHA-256 hashes of exact inputs and implementation
  inputs/                    Copied task, policy, data, tool and runtime sources
  <case>/
    public_view.json         Only what the agent interface may expose
    record.json              Private task, trace, states, final answer and usage
    review.fixture.json      Authored expected labels, NOT a human review
    result.fixture.json      Evaluator output using those software-test labels
    result.pending.json      Actual unresolved review status without those labels
```

`record.json` contains the resolved task, initial/final state and ordered trace. Each trace entry has `seq`, `actor`, `kind`, `elapsed_seconds`, `payload` and `visibility`. Private commits, event metadata and state checkpoints are distinguished from delivered tool results and user replies. Record observable actions and claims, not hidden reasoning.

The record also includes termination, final answer, `run_type`, model identity (null here) and measurements. In this pilot, input/output/total tokens and cost are null with `measurement_status: "not_applicable_no_model"`; attempted tool calls are measured, including errors and retries.

Results contain per-check verdicts/evidence, strict task success, ability diagnostics and separate five-axis results. `pending_review` has null task success while retaining deterministic findings. Infrastructure/evaluator errors are unscored. A review digest binds ratings to the exact run; editing the record invalidates them.

The reference helper's fixture annotations apply only to its fixed authored scripts. They do not interpret arbitrary Arabic, establish independent review or estimate model performance. Even a fixture-labelled pass remains a draft task requiring human validation.

Keep the private records and `inputs/` away from the agent. Only `public_view.json` is the agent projection. These are development cases; do not reuse their publicly documented scenarios as untouched held-out tests.

Future model runs must additionally preserve adapter/model settings, sampling configuration, usage coverage and a dated cost basis. Keep simulator/judge costs separate. Robustness requires matched MSA/dialect trials; no dialect score is computed here. See [evaluation](../evaluation/README.md).

## Arabic simulator development runs

`arabic-simulator-<timestamp>/` contains per-case run/evaluation evidence and a
`summary.json`. These runs call the user interpreter only; the evaluated-agent
actions are authored fixtures. The original 39 question labels have project-owner review R3; this does not
score the actual run conversations or establish independent language validation. Simulator usage, its completeness and unknown cost are reported
separately from agent Efficiency. Infrastructure errors are never language
failures or task scores. Keep unsuccessful attempts alongside successful reruns.

Current live runs use the direct OpenAI interpreter, with the requested/returned
model identity and prompt/schema identity recorded alongside usage. Earlier
Codex CLI records remain historical evidence for that adapter only; their
results cannot be reused as validation of the new adapter or a different model.
No-user tasks make no interpreter calls; scheduled user events still appear in
the trace. Scripted and mocked tests establish software behavior, not language
accuracy.

## Ten-task batch evidence

`batch-software-<timestamp>/` uses the same record/review/result separation and
adds a `case_kind` distinction: 61 cases execute authored actions through tools;
16 cases intentionally modify private evaluator inputs to test state invariants.
The latter are explicitly grader tests, not conversations that an agent executed.
Its manifest snapshots exact inputs and code, and checks that those sources did
not change during the run. The summary identifies all ten scenario IDs and the
expected versus observed failures. No evaluated-agent model is called.

## Eight-package interpreter evidence

`package-arabic-simulator-<timestamp>/` contains `report.txt`, `summary.json`,
`manifest.json`, copied `inputs/`, and one JSON record per attempted case. Each
case includes its authored question/setup, expected and observed fixed rule,
private interpretation audit, delivered reply, prerequisite results, receipt
validation, actual tool trace and evaluator output. The complete corpus has
120 cases (40 per variety), 48 positive tool/evaluator paths and 72 negative
controls. Selected subsets report their actual counts separately.

Every prerequisite question also calls the interpreter. Expected labels, private
task facts and grading keys stay outside API messages. The summary distinguishes
case matches, false consents, infrastructure failures and successful positive
continuations; a fallback caused by missing prerequisites cannot hide a failed
setup interpretation. Source hashes are rechecked after execution. Changed
inputs invalidate the run as evidence for a single tested revision.

Preserve failed runs alongside corrected reruns. Final evidence pointers and
limitations are maintained in [interpreter_extension.json](../docs/interpreter_extension.json).
The new model-authored corpus, its 12 distinct prerequisite variants and expected
replies were approved by the project owner in [R12](../docs/task_reviews.json) on
22 October 2026. Historical run snapshots preserve their review status at execution. Its live
interpreter usage is real, but agent actions/final answers are authored fixtures,
agent usage remains null and actual semantic/Quality grading stays pending.
Successful interpreter tests alone are not a full-loop agent score or a dialect
transfer score.

## Government Tasks 11–20

The [task catalog](../docs/government/tasks.md) and [batch pilot report](../docs/government/batch02_live_pilot.md) separate definitions from actual model answers. Batch workspace runs preserve complete input snapshots, real versioned files, request/response exchanges, pending evaluation and blank digest-bound reviews. Authored software controls are separate. Transport-timeout attempts and explicitly labeled recovery pairs remain visible; neither is human approval.

[Task21 and Task30 completion pilots](../docs/government/completion_live_pilot.md) retain every native API exchange, saved file, frozen input and blank review, plus a separate private evaluator-equivalence correction. The [completion audit](../docs/government/completion_audit.md) reports full-collection verification without treating these pilots as human admission.
