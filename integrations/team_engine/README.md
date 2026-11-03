# Pinned team engine bridge

`TeamPack.open_session` now supplies a `TeamSession` to the same `runtime.lifecycle.run_session` used by local packs. The duplicate outer agent loop has been removed. The pinned worker remains a versioned backend for native state, event ordering, permission and grading contracts; this is not a rewrite of those internals. Records identify both the common driver and selected backend. See [architecture and verification](../../docs/RUNTIME_AND_BENCHMARKS.md).

The trusted plugin `integrations.team_engine.bridge:register` exposes the team's ten Islamic/commercial scenarios at commit `b85315bc57a95a4ced88361a273cccbf50b512c8` as pack `team-reviewed`.

It materializes that existing local Git object into an ignored cache under `runs/`, then executes the original engine in a separate Python process. Only public views reach the evaluated agent. Original snapshots, event/commit ordering and native grading are retained in `record.team_record`. Caller action IDs stay consistent in subsequent public messages; native IDs remain unchanged in the original trace and their mapping is recorded. The bridge supports the native protocol's intermediate `assistant_message` action when the task permits it.

The team engine keeps its original schema subset and question-only simulator contract; the education/healthcare engine keeps its stronger JSON Schema and structured HP1 approvals. Both are selected through the same pack registry, rather than pretending their internal trace formats are identical. This is interface integration, not an upstream migration or rewrite.

The team pack is optional and kept separate from the 48 education/healthcare cases. Its review form follows the upstream evaluator's human-review contract; local education/healthcare still require two independent reviews. No software-fixture review is applied automatically. Native and normalized results are both retained.

The normalized report applies Sarj's common strict rule: a known required failure or agent/budget termination is a failure even if other human criteria are pending. The original evaluator result remains unchanged under `native_evaluation`. Native records used for grading carry the actual outer execution kind/model and measured usage; original engine records are also retained.

```sh
uv run python scripts/sarj.py run --config configs/archive/team-reviewed/run.team.json
```

This default configuration uses scripted users and reference agents, requiring no model credentials or inference network calls. A new or single-branch clone must first supply the pinned Git object with `git fetch origin b85315bc57a95a4ced88361a273cccbf50b512c8`. This downloads the dependency without checking it out. Once that object is available, the bridge itself runs offline.

For real agents use [run.team.hybrid.json](../../configs/archive/team-reviewed/run.team.hybrid.json), with `SARJ_MODEL`, `SARJ_USER_MODEL` and `OPENAI_API_KEY` in the environment. The user model must be an explicit `openai/MODEL` because the team's original interpreter uses the official OpenAI Responses endpoint. Agent and simulator models are configured separately, even if the same model snapshot is chosen.

Hybrid mode reuses the original `openai_interpreter_for` factory and `load_trial(..., simulator_mode="hybrid")`. The interpreter identifies dialogue acts and evidence from visible conversation only; the existing controlled user supplies authored facts and enforces permission/disclosure gates. It receives no task state, hidden user profile, tools or grading answers. Unsupported or invalid interpretations are retained as evidence rather than silently repaired. Free-form `llm` users are not supported for this pack.

The versioned local extension [simulator_overlay.py](simulator_overlay.py) fixes two observed confounds without editing the pinned checkout. Return terms use value/source bindings; a separately logged refund-status extraction stage checks the current order/item and explicit assistant disclosure. Timing after receipt alone cannot establish an explicit no-immediate-refund statement. The supported negation checks are conservative language controls, not a claim of complete Arabic coverage. The registration profile separately classifies identity verification versus submission. An identity label cannot override explicit submission wording. Repeated name questions may repeat an already delivered authored name, without increasing the original fact-rule counter or producing approval.

Both affected profiles make two bounded interpreter calls per question (return status only for actual return-consent questions); no retry is hidden in that pipeline. Usage and phase logs include both calls. Worker deadlines cover both stages. Other package profiles retain their original interpreter. Scripted behavior and task data are unchanged. Native outcome, scope, prerequisite and stale-disclosure checks remain intact; receipt replay uses the same versioned fact-clarification controller. Grading rejects extension source/version mismatches rather than applying changed simulation semantics to historical receipts. Exact versions and hashes are recorded.

[Two-case rerun configuration](../../configs/archive/team-reviewed/run.failed2.hybrid.json) and [the follow-up report](../../docs/archive/2026-11-01/simulator_fix_report.md) cover actual model trials separately from frozen-dialogue, negative and authored positive controls.

`record.user_simulator` and `record.team_record.simulator` contain interpreter metadata, separate usage and bounded call logs. The native interpreter makes direct API requests in its isolated worker; these are outside Inspect's model-call log. They are never included in evaluated-agent token totals. Requests use `store=false`, no retries, explicit time/output budgets and no tools. These controls do not establish semantic validity; human review remains required.
