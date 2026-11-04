# Compatibility with the latest team engine

## Operational update: 25 October 2026

Both implementations now run through the shared `EvaluationPack` interface and `scripts/sarj.py`. The [isolated team bridge](../integrations/team_engine/README.md) registers the original ten commercial/Islamic tasks at the pinned commit as `team-reviewed`; the local `education` and `healthcare` packs retain their current handlers and two-review grading. Reference parity checks compare native state, event/commit traces and grader outcomes, normalizing generated receipt IDs; final reference confirmations bind to actually observed receipts. All ten team references retain pending human review and no deterministic failure.

This is a working interface bridge. The 48 education/healthcare records are not migrated into the upstream `Trial`; internal schemas, consent formats and review contracts remain distinct and explicit. Native team records are preserved rather than flattened into the local trace. The comparison below remains the rationale for those adapters.

The local data build is based on team commit `5d4dec0eddb95a576a165dd7ef5812b2421075b1`. The latest fetched team commit inspected for this assessment is **`b85315bc57a95a4ced88361a273cccbf50b512c8`** (`FETCH_HEAD` at inspection). This is a code/interface comparison; the local corpus has not been merged into or executed by that newer engine.

The 48 task records preserve the team's `0.5-draft` envelope: request, language/provenance, protocol, environment references, checks, ability mapping and five axes. Their additional `benchmark_metadata` is an explicit local corpus extension. Sharing the authoring envelope does **not** establish runtime compatibility.

| Boundary | Local education/healthcare corpus runtime | Team engine at the inspected commit |
| --- | --- | --- |
| Discovery | Reads `benchmark/{education,healthcare}/tasks.json`; family metadata routes local bindings. | Trusted registry in [`runtime/catalog.py`](https://github.com/Sarj-Arabic-Harness/Sarj/blob/b85315bc57a95a4ced88361a273cccbf50b512c8/runtime/catalog.py) registers commercial/Islamic legacy IDs and scenario packages only. These 48 IDs are absent. |
| Tool handler | `Handler(task, state).call(name, arguments, context)` returns an `ok/result` or `error` envelope and boolean `committed`. Context carries trusted approvals and trace. | Loader imports module-level `execute(state, name, arguments)` returning [`ToolResult(data, committed)`](https://github.com/Sarj-Arabic-Harness/Sarj/blob/b85315bc57a95a4ced88361a273cccbf50b512c8/runtime/types.py), with documented errors raised as `ToolError`. |
| Action envelope | Tool action includes unique caller `call_id`; HP1 question may include structured `proposal`; healthcare final content can be an object. | [`Trial.step`](https://github.com/Sarj-Arabic-Harness/Sarj/blob/b85315bc57a95a4ced88361a273cccbf50b512c8/runtime/environment.py) expects exact tool keys without caller `call_id`, generates IDs itself, accepts `ask_user` with question only and requires string final content. |
| Schema validation | python-jsonschema Draft 2020-12 with formats; corpus uses `oneOf`, `const`, `date` and `date-time`. | [`runtime/schema.py`](https://github.com/Sarj-Arabic-Harness/Sarj/blob/b85315bc57a95a4ced88361a273cccbf50b512c8/runtime/schema.py) is an explicit subset: `anyOf` and supported typed constraints, no `oneOf`/`const`, and only email format. Unknown keywords/formats fail setup. |
| User simulation/consent | HP1 host checks structured proposal against delivered availability and records scoped approval/decline. Human review checks the actual wording. | Team engine has its own scripted/hybrid/package user implementations. Its question-only path is not this corpus's structured approval contract. |
| Trace and result | Events carry `type`, arguments/observation and host snapshots/commit flags; record has `task_snapshot` and `final_response`. | Team trace uses actor/kind/payload/visibility, separate snapshots/commit events; record uses `task` and `final_answer`. |
| Evaluation | Local `evaluation.education`/`healthcare` bindings and evidence-bound human-review aggregation interpret the local record. | Registry/package check bindings and trace interpretation follow the team engine's own interfaces. Existing local checkers cannot simply consume its records. |

## Work needed for integration

First register the education/healthcare data and trusted implementations in the team catalog without allowing task text to select arbitrary executable modules. Adapt handlers and documented errors to `execute`/`ToolResult`, while carrying the trusted task scope and approval ledger needed for authorization and preserving per-trial reset/idempotency.

Then define an action/consent/final-response bridge. Caller IDs, structured proposals and object finals must survive without losing auditability or weakening permissions. Expanding the team's validated schema subset, or providing a reviewed equivalent conversion, is necessary before these contracts can load. Dropping unsupported constraints silently is not an integration method.

Finally bridge records and evaluator evidence: preserve observation ordering, forbidden attempts, transient state changes, committed effects, delivered approval/decline and final facts. Re-run source/fixture checks, the 48 authored references, legitimate alternatives and adversarial regressions through the selected engine, then establish that manual review evidence refers to the actual new trace. Equivalent output alone does not establish equivalent consent or preservation behavior.

No engine bridge, drop-in integration, remote merge or provider/model evaluation is claimed by this local corpus. The local CLI and formal benchmark profile document a working development path while that integration remains separate work.
