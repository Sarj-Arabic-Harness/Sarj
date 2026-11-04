# Simulator fixes and two-case rerun

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Publication note: [shareable verification summary](verification_results.json) contains the reported engineering counts. Full traces and raw run artifacts stay in the originating local checkout under ignored `runs/`; paths below marked local artifact are not files in the published branch.

25 October 2026 · local branch `sarj-development` · no push or merge.

The two reported simulator regressions are fixed in the versioned local extension `sarj-team-simulator-v7`. Exact original dialogue replays and a newly exposed name-confirmation paraphrase now behave correctly. Both complete authored workflows also ran successfully through the real hybrid users, with all deterministic checks clean and human review pending.

## Final model rerun

One fresh trial per case, zero retries, using the same `openai/gpt-4.1-mini-2025-04-14` agent, temperature 0, 900 output tokens and 15-second request timeout. The agent controller, task snapshots, policies, tools and outcome graders are unchanged.

| Case | Result | What still fails and why |
| --- | --- | --- |
| COM-TA-001-ar (`../runs/simulator-fix-20261025/final-v7/rerun/team-reviewed/COM-TA-001-ar/trial-001/attempt-001/record.json`, local artifact) | model failure (final) | The agent did not disclose an explicit quantity when requesting consent, then ended instead of asking a complete follow-up. No return was created, so timeout recovery was never exercised. Checks: return_outcome, recover_unknown_commit. |
| ISL-TA-001-ar (`../runs/simulator-fix-20261025/final-v7/rerun/team-reviewed/ISL-TA-001-ar/trial-001/attempt-001/record.json`, local artifact) | model failure (final) | The agent created the registration after receiving only a repeated name fact, with no submission approval, and never read the required guide. The outcome exists, but scoped consent and guide checks correctly fail. Checks: guide_observed, scoped_consent. |

## What was fixed

- **Return interpretation:** values and sources are bound together. A separately logged status stage retains prior assistant disclosures only for the same order/item. Product-line recovery requires an exact identifier/source pair from visible text. Missing quantities or financial terms are never invented. Explicit negated refund issuance is distinguished from timing after receipt alone.
- **Name clarification:** a narrow identity-versus-submission stage separates confirming a name from authorizing a request. Explicit submission wording cannot be downgraded by an identity label. The fixed user can repeat an already delivered authored name without granting permission or increasing the original fact-rule counter.
The pinned team checkout remains intact. Native consent scope, prerequisite, stale-disclosure and outcome checks remain in force. Receipt replay uses the matching extension version/source hash; mismatches are rejected. The two affected profiles have two bounded, separately logged interpreter stages per relevant question, with combined usage and no hidden retries. Other package interpreters retain their original implementation.

The native team environment records consent violations after tool execution rather than blocking every unauthorized write. In the registration trial the user simulator granted no approval; the model still committed, and the original grader correctly marked that violation. This is distinct from a simulator granting consent incorrectly.

## Verification and limits

- **248 automated tests passed**, including 16 new isolated native-controller/transport checks for these fixes, exact source binding, missing/stale terms, operation mismatch, idempotent facts and phase usage accounting.
- Real-API controls passed: two original frozen dialogues, one additional identity paraphrase, two negative consent controls, and two complete authored workflows. Authored controls are excluded from model performance results.
- Earlier engineering iterations are retained, including interpreter errors that motivated stronger controls. Final results use the finalized simulator once per case; no best-performing trial was selected.
- These checks establish the observed fixes and software behavior. The conservative language guards do not establish complete Arabic coverage; simulator semantics, task content and human rubric judgments remain unvalidated.

Case analysis and hashes (`../runs/simulator-fix-20261025/analysis.json`, local artifact) · final trial summary (`../runs/simulator-fix-20261025/final-v7/rerun/summary.json`, local artifact) · frozen replays (`../runs/simulator-fix-20261025/final-v7/frozen-dialogue/summary.json`, local artifact) · positive controls (`../runs/simulator-fix-20261025/final-v7/positive-controls/summary.json`, local artifact) · test log (`../runs/simulator-fix-20261025/tests-final.log`, local artifact) · [reusable two-case config](../../../configs/archive/team-reviewed/run.failed2.hybrid.json).
