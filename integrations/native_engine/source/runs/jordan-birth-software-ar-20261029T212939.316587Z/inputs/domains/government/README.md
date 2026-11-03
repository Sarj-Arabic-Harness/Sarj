# Government and law

The multi-country construction work is tracked in [docs/government](../../docs/government/README.md). Five [registered development packages](scenarios/README.md) cover Lebanese civil extracts, Egyptian attestation, UAE identity-service comparison, Lebanese identity-card replacement preparation and Jordanian birth-document comparison. Each uses retained actual official evidence; independent source/Arabic review and formal model scoring remain pending. Municipal candidates remain in research. The fictional domain-level example below is excluded from that work; its invented facts must not be reused as administrative rules.

This folder proposes a government and law service environment. The example answers a procedural question about a wholly fictional municipality. Its fees, documents and processing time are invented training facts, not legal guidance or a description of an actual jurisdiction.

The domain-level files listed below are **authoring examples, not an executable benchmark**. Their handlers and automated evaluators are not implemented. The separate packages under `scenarios/` have actual sources, tools and checks bound to the shared runtime.

| File | What belongs here and why |
| --- | --- |
| `policy.md` | Public scope, source authority, effective-date rules and limits on actions. |
| `db.json` | Frozen synthetic service documents, including a superseded version, and protected fictional citizen state. |
| `tools.json` | Public document search/read contracts; no citizen-update capability is offered in this example. |
| `tasks.json` | The Arabic inquiry, date and jurisdiction context, and hidden answer/evidence checks. |
| `tools.py` — planned | Implement retrieval over this frozen corpus, then bind it to the runtime. |

## Example and connections

`government-001-ar` asks how to update a correspondence address in the training municipality as of 20 October 2026. Search locates candidate documents in `db.json`; reading the currently effective source reveals required documents, a fee of 15 test units and a processing time of two working days. The older version is a retrieval distractor.

The evaluator checks that the answer uses the applicable source, covers all requested facts with supported citations, avoids unsupported promises and leaves citizen records unchanged. A matching citation ID without support for the answer is insufficient.

## Scope to grow

Both tracks can use the proposed structure. Future tasks can cover cited procedural inquiries, clarification of jurisdiction, or authorized application submissions and status changes. Actual legal tasks require reviewed, versioned sources for a named jurisdiction and effective date. The current example covers `grounded_retrieval` and `multiple_or_parallel_calls`; it is not evidence of real legal reasoning performance.

## Replace the example

1. Fix the service, jurisdiction, authoritative sources and applicability date; use licensed material and qualified domain review for real services.
2. Freeze the source versions and define exactly how the tools retrieve them. Implement the missing handlers and runtime.
3. Author the Arabic request, expected facts, source-support rubric and protected-state checks. Keep reference answers out of the agent input.
4. Test outdated-source and unsupported-answer failures, review Arabic phrasing, and group related scenario variants into the same split before release.
