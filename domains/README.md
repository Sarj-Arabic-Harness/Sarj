# Domains

The same task format and runtime contract serve all five domains.

| Folder | Included example | Primary track |
| --- | --- | --- |
| [education](education/README.md) | Read a fictional course policy and marks, then calculate the weighted result. | Grounded inquiry |
| [healthcare](healthcare/README.md) | Arrange a fictional routine appointment with explicit consent. | Transactional action |
| [islamic](islamic/README.md) | Clarify elapsed time and retrieve Bayynat's administrative inquiry-follow-up guidance. | Grounded inquiry |
| [commercial](commercial/README.md) | Follow changed return intent and recover from a write timeout without a duplicate. | Transactional action |
| [government](government/README.md) | Actual-source Lebanon civil-extract development inquiry, plus a separate unregistered fictional authoring example. | Grounded inquiry |

These are authoring examples, not a five-task evaluation release. Each domain should eventually include both tracks and a reviewed spread of task types and abilities.

## Common files in each folder

| File | Purpose |
| --- | --- |
| `README.md` | Domain scope, file map, example explanation, and what to implement next. |
| `policy.md` | Public service rules that the agent must follow. |
| `tools.json` | Public tool descriptions, argument/return schemas, app names, effects and errors. |
| `db.json` | Synthetic starting records and frozen source documents; reset for every trial. |
| `tasks.json` | Task array: public request, private setup, simulator/events, evaluation checks. |
| `tools.py` | Executable handlers for Islamic/commercial tasks and the government scenario package; the remaining domain-level examples are specifications. |

Use shared data for common entities; use a task's optional `environment.initial_state` for a complete replacement snapshot. Keep documents in `db.json` initially. Add `documents/` with its own README only if real frozen attachments make a separate folder useful.

Tool descriptions are public; database contents are available only through the permitted tools. Tasks and checks must never be serialized wholesale into the agent prompt. Do not put real patient, customer, student, or government records in these fixtures.

The first expansion adds four standalone packages under each of
`islamic/scenarios/` and `commercial/scenarios/`. Each package keeps its request,
policy, tool contracts and implementation, database, user rules, checks and source
notes together. These eight packages are content-approved, registered with the
shared runner and validated by offline software tests. See the
[first-batch inventory](../docs/batch_01.json) and
[package file guide](../docs/batch_01.md).

Islamic/commercial tasks and the new [government inquiry](government/scenarios/lb_civil_extract_inquiry/README.md) use `0.5-draft` and are executable development material with all five axis definitions. Human run-level semantic/Quality review is pending, and dialect Robustness is unmeasured. The government package additionally awaits independent administrative/Arabic source review. Education, healthcare and the older fictional government domain-level example remain `0.4-draft` specifications.
