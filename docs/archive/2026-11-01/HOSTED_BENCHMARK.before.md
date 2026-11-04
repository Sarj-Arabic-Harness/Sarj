# Low-cost hosted benchmark execution

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

[Completed 28 October run](../../../reports/hosted/2026-10-28/REPORT.md): 313 actual
versions, outcomes, accounting, fixes and local inline sample/output viewer.

`scripts/run_hosted_benchmark.py` uses the existing `run_experiment` path with
native function calls. It runs 150 English versions, 150 Arabic versions, ten
current team workflows with the hybrid controlled user, and three government
workflows without an interactive user. These are separate named populations;
English/Arabic pairs and repeated smoke trials do not inflate case counts.

The explicitly selected hosted snapshot is `gpt-4.1-mini-2025-04-14` for the
evaluated agent. The hybrid interpreter is configured separately with the same
snapshot, a fresh restricted context and 1,024 output tokens. Evaluated agents
have 4,000 output tokens, temperature zero and the unchanged per-task limits.
There are no infrastructure retries, fallback models or repaired actions.
No local weights or inference server are loaded by this command. Hosted evaluation sends the public task inputs and tool-delivered source evidence to the selected API; full private authoring records are not forwarded.

[Official model capabilities](https://developers.openai.com/api/docs/models/gpt-4.1-mini)
include function calling. [Published standard token prices](https://developers.openai.com/api/docs/pricing)
checked for this run are $0.40/M input and $1.60/M output; cached-input pricing
can reduce the actual bill. This command deliberately does not enable built-in
paid tools or regional processing.

## Run

With the existing source caches prepared, supply the credential through the
process environment or hidden terminal input, never a tracked configuration:

```sh
uv run python scripts/run_hosted_benchmark.py --smoke --api-key-stdin \
  --output runs/my-hosted-smoke --max-usd 5
uv run python scripts/run_hosted_benchmark.py --api-key-stdin \
  --budget-db runs/my-hosted-smoke/budget.sqlite --output runs/my-hosted-full
```

`--smoke` selects one case from every paired family in both languages, one
Islamic and one commercial workflow, and one government workflow: 13 versions.
The full run selects all 313 versions. Keep these as separate experiments and
preserve earlier attempts. Reusing `--budget-db` shares the spending cap across
smoke and full runs; it never resumes/retries a case or merges populations.

The cross-process SQLite ledger reserves a conservative cost bound before each
agent/interpreter request. It includes request bytes, framing allowance and the
maximum output tokens. Reported usage settles the reservation; unknown usage
retains its full reserved cost. Input is charged at uncached list prices for a
conservative estimate. The ledger contains accounting only: no key, prompt or
response. Its estimate is not an invoice. The native worker forwards the same
guarded transport to both the primary and supplementary overlay interpreters.

Execution stops after an infrastructure/grader problem, preserving completed
receipts and reporting the unexecuted population. It does not turn the remaining
cases into failures or invent results. A budget stop is an engineering condition,
not evidence that the model failed the underlying task.

## Inspect

Each group keeps its exact configuration, source/code hashes and individual
records/evaluations in the output folder. `results.json` reports completed trials,
classifications, source-native clinical outcomes and budget accounting. Full
records contain private state and belong in ignored local storage. The observer
prints per-trial progress and spending estimates without credentials.

Human translation, education semantics, clinical validity and simulator behavior
remain independent reviews. A well-formed response is not an automatically
approved semantic answer. No human scores are manufactured by this runner.

`scripts/report_hosted_benchmark.py --run RUN --output NEW_FOLDER` renders saved
requests and actual model responses inline as HTML and Markdown. Optionally pass
`--regrades RUN/regrade` for versioned native evaluations bound to original
record/evaluation hashes. It makes no model calls, excludes regrade files from
population counts, and never changes owner notes or approvals.
