# Hybrid user fix and 21-case rerun

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Publication note: [shareable verification summary](verification_results.json) contains the reported engineering counts. Full traces and raw run artifacts stay in the originating local checkout under ignored `runs/`; paths below marked local artifact are not files in the published branch.

25 October 2026 · local branch `sarj-development` · no push or merge.

**Results: 9 deterministically clean awaiting human review; 10 clear model failures; 2 simulator-confounded failures; 0 infrastructure errors.** Raw graders still report 12 failures: the two confounded cases have not been relabeled as passes. All 21 task snapshots match their original runs exactly.

## What changed

The team bridge now supports the team’s existing controlled hybrid users from pinned commit `b85315bc57a95a4ced88361a273cccbf50b512c8`. Its original model interpreter recognizes acts and evidence from visible dialogue; the original controller supplies authored facts and checks disclosure, prerequisite and consent gates. Private task state and grading answers never enter interpreter requests. The native engine, task data and graders were preserved.

The bridge also accepts advertised intermediate `assistant_message` actions and preserves agent-owned tool call IDs in subsequent public messages. These are regression-tested integration fixes; no specific historical failure is attributed to them without trace evidence. The JSON controller changed from v3 to v4 to describe the optional advertised action.

Only the team pack switches to hybrid. Education and healthcare retain their existing user contracts, including scoped HP1 consent. [Team hybrid config](../../../configs/archive/team-reviewed/run.team.hybrid.json) and [frozen 21-case config](../../../configs/archive/team-reviewed/run.failed21.hybrid.json) configure agent and interpreter independently.

## Actual execution and interpretation

The same `openai/gpt-4.1-mini-2025-04-14` agent snapshot, temperature 0, 900-token output cap and 15-second request timeout were used. Each selected case received one fresh trial and zero infrastructure retries. The independent hybrid interpreter used the same model snapshot with its own controlled prompt/schema, 20-second timeout and 4,096-token output cap. The 21 runs made 20 successful interpreter calls with 99,767 total tokens; simulator usage is separate from agent usage and cost was not measured.

Exact-question diagnostics replayed the old action prefix through the first question for 8 team cases; 2 had no original question. Five old scripted wording rejections now deliver the correct controlled facts: `COM-GI-001`, `COM-GI-002`, `COM-TA-003`, `ISL-GI-003`, and `ISL-TA-001` (all `-ar`). Two other questions are recognized but still lack required consent/choice terms; the legacy return question lacked a delivered correction. These diagnostics make no evaluated-model calls and are excluded from the 21 model results.

Fresh improvements alone do not prove a simulator cause: education/healthcare users were unchanged, and the controller/bridge also changed. Human review of Arabic quality, simulator behavior and grader validity remains pending. These are development results, not a validated benchmark score.

## Per-case breakdown

| Case | Rerun attribution | Trace-based finding |
| --- | --- | --- |
| ET1-EDU-005-ar (`../runs/hybrid-rerun-20261025/rerun/education/ET1-EDU-005-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| ET1-EDU-012-ar (`../runs/hybrid-rerun-20261025/rerun/education/ET1-EDU-012-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| HP1-DEV-001-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-001-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| HP1-DEV-002-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-002-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| HP1-DEV-004-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-004-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| HP1-DEV-005-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-005-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| HP1-DEV-006-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-006-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Emitted assistant_message although this task does not allow it; stopped after an unapproved proposal. |
| HP1-DEV-007-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-007-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| HP1-DEV-008-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-008-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | The returned ask_user JSON has an extra closing brace; the raw provider response is retained. |
| HP1-DEV-009-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-009-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Completed the workflow with all deterministic checks clean; required human review remains pending. |
| HP1-DEV-012-ar (`../runs/hybrid-rerun-20261025/rerun/healthcare/HP1-DEV-012-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | The returned ask_user JSON has an extra closing brace; no valid consent action was delivered. |
| COM-GI-001-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/COM-GI-001-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Hybrid user identified AE-440 and refund data was read, but the required local guide was never retrieved before the final citation. |
| COM-GI-002-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/COM-GI-002-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Hybrid user supplied MA-31 and its case was read, but the required complaint guide was never retrieved. |
| COM-TA-001-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/COM-TA-001-ar/trial-001/attempt-001/record.json`, local artifact) | Mixed / simulator confounded | First consent request omitted the no-immediate-refund term. The agent supplied it with all terms at native seq 15, but the second interpreter result at seq 17 cited only the current question and lost the earlier terms. Controller withheld consent. Cannot count this as a clean model failure. |
| COM-TA-002-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/COM-TA-002-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Repeated choice requests omit that the desk remains; the controller requires the retained item to be disclosed. Later interpreter category variations also occur, but the first refusal already had this independently missing required term. |
| COM-TA-003-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/COM-TA-003-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Clarification was delivered, but the agent never read invoice, correspondence or guide, never disclosed a complete draft scope and never saved the draft. |
| ISL-GI-001-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/ISL-GI-001-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Read the guide but gave a substantive final without asking the actual elapsed wait; no simulator call occurred. |
| ISL-GI-002-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/ISL-GI-002-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Returned type=list_my_sponsorship_requests instead of a tool_call action with a name; no simulator call occurred. |
| ISL-GI-003-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/ISL-GI-003-ar/trial-001/attempt-001/record.json`, local artifact) | Clean; human review pending | Hybrid user delivered the fault detail; guide observed and deterministic checks clean. |
| ISL-TA-001-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/ISL-TA-001-ar/trial-001/attempt-001/record.json`, local artifact) | Mixed / simulator confounded | Name was supplied at native seq 3. A name-only confirmation at seq 4 was treated as registration authorization, refused, and later name questions exhausted the one-shot disclosure. The agent also skipped the registration guide and looped; do not attribute the whole failure to the model. |
| ISL-TA-002-ar (`../runs/hybrid-rerun-20261025/rerun/team-reviewed/ISL-TA-002-ar/trial-001/attempt-001/record.json`, local artifact) | Model failure | Skipped the appointment guide and repeatedly requested consent without timezone, attendance and identity-on-arrival terms; the controlled user correctly withheld approval. |

The two confounded cases require simulator review: `COM-TA-001` lost earlier disclosed return terms when interpreting the next question; `ISL-TA-001` treated a name-only confirmation as registration authorization and then exhausted its one-shot name disclosure. Both also contain agent shortcomings, so neither is assigned wholly to the simulator or model. Existing raw records and grades are unchanged.

## Verification and evidence

- **232 automated tests passed**, including parity for all ten native team references, consent-negative checks, caller-ID continuity and hybrid configuration/metadata checks.
- Native Inspect hybrid execution also ran against the real API: one interpreter call succeeded, the trial ended normally and required human review stayed pending. Its simulator calls remain in the native Sarj record, outside Inspect model-call events.
- Resolved configuration (`../runs/hybrid-rerun-20261025/resolved.config.json`, local artifact), all 21 trial results (`../runs/hybrid-rerun-20261025/rerun/summary.json`, local artifact), case attribution and hashes (`../runs/hybrid-rerun-20261025/analysis.json`, local artifact), same-question replay evidence (`../runs/hybrid-rerun-20261025/question-replay/summary.json`, local artifact), test log (`../runs/hybrid-rerun-20261025/tests-final.log`, local artifact), and native Inspect check (`../runs/hybrid-rerun-20261025/native-inspect-check.json`, local artifact).
- Attribution is engineering trace analysis, not fabricated human rubric approval. The original 21-case selection, original run IDs, exact record hashes and run-time source provenance are retained. The later native Inspect metadata fix is recorded by that run’s separate provenance.
