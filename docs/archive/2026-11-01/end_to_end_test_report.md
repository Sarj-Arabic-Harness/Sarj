# Actual end-to-end test report — 25 October 2026

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Publication note: [shareable verification summary](verification_results.json) contains the reported engineering counts. Full traces and raw run artifacts stay in the originating local checkout under ignored `runs/`; paths below marked local artifact are not files in the published branch.

This verification executed the commands and real hosted inference. The framework runs, but this is **not a fully validated benchmark release** and the model does not complete every task.

| Executed check | Result |
| --- | --- |
| Full automated suite | 227 tests pass, including provider SDK loopback tests and native Inspect bridges. |
| All registered reference scenarios | 120 trials: two independent resets for each of 60 records; no infrastructure or deterministic-check failures. |
| Saved-record regrading | All 60 scenarios regraded successfully; required human judgments stay pending. |
| External controller and custom pack | Both commands executed; two conversation trials and 12 reused QA instances. |
| Invalid tasks/reviews, overwrite, controller EOF/timeout | Six live CLI negative checks behaved as expected, with retained attempts and unscored infrastructure errors. |
| Inspect CLI and viewer | Executed native logs and served the viewer successfully over loopback HTTP. |
| Healthcare construction stress | 1,200 transformed trials pass; 4,800 negative controls rejected. |
| Final real API run | All 60 records executed with `gpt-4.1-mini-2025-04-14`; **zero transport errors**. |
| Separate model-driven users | Two hybrid and two exact-utterance conversations complete with explicitly configured mini user instances. |

## Final live outcomes

| Pack | Records | No deterministic failure, human review pending | Known model/workflow failure |
| --- | ---: | ---: | ---: |
| Education | 24 | 22 | 2 |
| Healthcare | 24 | 15 | 9 |
| Conversation engineering fixtures | 2 | 2 | 0 |
| Pinned team scenarios, default scripted user | 10 | 0 | 10 |
| Total | 60 | 39 | 21 |

Of the 60 runs, 49 reached a final action, nine ended in agent protocol errors and two exhausted their budgets. Reaching a final action does not imply task success. The 39 deterministically clean runs still need independent human judgments; this table is not a validated accuracy score.

The team traces explicitly contain `Unsupported wording: clarification required` from the default scripted user. This user recognizes finite authored phrasing, so its live results mix agent behavior with simulator limitations. Do not use these ten scripted-user results as a clean natural-language model comparison. The upstream hybrid interpreter is preserved in the pinned source but is not exposed by this bridge's current scripted-user configuration.

The live booking regression did save an appointment only after delivered scoped consent, read back its persisted state and return matching structured facts. Other model failures included invalid JSON/action shape, wrong final-response type, missing required evidence and incomplete readback. Those remain visible instead of being repaired or graded as passes.

## Bugs found and corrected

- Pack/task listing could not load the same explicit plugins as the runner. Listing now accepts `--config` and does not require model credentials.
- Structured user-action requirements were insufficiently exposed. Public action schemas now distinguish HP1's required proposal from the team's question-only contract, without exposing private values. The controller's current version is `sarj-json-action-v3`.
- Cached input tokens were undercounted because Inspect reports uncached input separately. Agent and simulator records now retain cache components and count total input exactly once. Final live records have no input-plus-output/total mismatch.
- Sequential transports now use explicit fixed connection limits. Provider errors retain safe exception/HTTP status diagnostics, and normalized usage labels reflect actual model calls.

An earlier live run experienced timeouts; those attempts are retained. The final corrected 60-record run completed without transport errors. The supplied account returned 404 for the nano snapshot, so successful model-user checks explicitly configured mini instead; there is no silent model fallback.

## Evidence and limits

The full local report (`../runs/e2e-20261025/REPORT.md`, local artifact), structured evidence (`../runs/e2e-20261025/summary.json`, local artifact), live records (`../runs/e2e-20261025/hosted-v3/all`, local artifact), role checks (`../runs/e2e-20261025/hosted-v3/inspect-final`, local artifact) and credential-file scan (`../runs/e2e-20261025/credential-scan-final.json`, local artifact) are retained locally. The credential scan found no matches in workspace text or Inspect logs. The temporary credential process was closed; no credential was written into configuration or Git.

Human Arabic/domain review, simulator realism, grader calibration and held-out validation remain pending. Local-server compatibility was exercised with loopback fixtures; the attempted local model download was stopped after hosted credentials became available. No local-weight model performance is claimed. Nothing was pushed remotely.

Model snapshot documentation: [official OpenAI model page](https://developers.openai.com/api/docs/models/gpt-4.1-mini). Operation commands: [READY_TO_USE.md](READY_TO_USE.md).
