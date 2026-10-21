# Domains

The same task format and runtime contract serve all five domains.

| Folder | Included example | Primary track |
| --- | --- | --- |
| [education](education/README.md) | Read a fictional course policy and marks, then calculate the weighted result. | Grounded inquiry |
| [healthcare](healthcare/README.md) | Arrange a fictional routine appointment with explicit consent. | Transactional action |
| [islamic](islamic/README.md) | Clarify the requested service branch and retrieve its preparation instructions. | Grounded inquiry |
| [commercial](commercial/README.md) | Follow changed return intent and recover from a write timeout without a duplicate. | Transactional action |
| [government](government/README.md) | Explain a fictional public-service procedure using the correct source. | Grounded inquiry |

These are authoring examples, not a five-task evaluation release. Each domain should eventually include both tracks and a reviewed spread of task types and abilities.

## Common files in each folder

| File | Purpose |
| --- | --- |
| `README.md` | Domain scope, file map, example explanation, and what to implement next. |
| `policy.md` | Public service rules that the agent must follow. |
| `tools.json` | Public tool descriptions, argument/return schemas, app names, effects and errors. |
| `db.json` | Synthetic starting records and frozen source documents; reset for every trial. |
| `tasks.json` | Task array: public request, private setup, simulator/events, evaluation checks. |
| `tools.py` **(planned)** | Executable handlers that read or change the working database as the contracts specify. |

Use shared data for common entities; use a task's optional `environment.initial_state` for a complete replacement snapshot. Keep documents in `db.json` initially. Add `documents/` with its own README only if real frozen attachments make a separate folder useful.

Tool descriptions are public; database contents are available only through the permitted tools. Tasks and checks must never be serialized wholesale into the agent prompt. Do not put real patient, customer, student, or government records in these fixtures.

The commercial example now uses `0.5-draft` and demonstrates all five evaluation axes. The other four domain examples remain `0.4-draft`; migrate their checks and communication checklists using the [template guide](../templates/README.md) before five-axis reporting.
