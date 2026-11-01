# B02 — first expansion batch

Ten content-reviewed development tasks: five Islamic services and five commercial support.
This is the first expansion batch after the original ten-task B01 pilot.

`manifest.json` lists tasks and status. `review_packet.json` is the owner-facing
content packet; its original hashes bind the recorded approval to the archived files.
`source_index.json` records sources inspected on 31 October 2026, their precise
use and synthetic additions. `validation_plan.json` lists checks still to run.

Each scenario has `task.json`, `policy.md`, `tools.json`, `tools.py`, `db.json`,
`source_notes.json`, `simulator.py`, `simulator_rules.json`, `events.json`,
`events.py`, `checks.py`, `reference.json` and `validation_cases.json`.
Public policies/contracts are separated from private facts, reference paths and
grading. All records and service actions are fictional local simulations.

`support.py` provides small draft component helpers, not a model runner.
`simulator.py` accepts a typed interpretation of an actual agent question and
returns controller-owned fixed replies. The interpretation must cite text spans
from that question. It cannot generate facts or grant permission. Natural Arabic
meaning and consent disclosure still need a validated interpreter and review.

`check_construction.py` only parses, checks schemas/references and compiles source
syntax. It does not execute tools, simulate conversations or score models.
`test_components.py` is prepared for the post-review software-validation phase.
`fixture_harness.py` replays authored test actions and typed interpretations only;
it makes no model calls and must not be reported as an autonomous agent solution.
The existing catalog, runner, original task approvals and historical packages
remain unchanged. Runner integration and real-model runs are pending.

## Review

All ten B02-v1 cards were reviewed by the project owner in chat on 31 October 2026.
See `reviews/B02-v1-approval.json` and the immutable pre-approval ZIP snapshot.
Approval covers the displayed MSA requests, facts, rules, interactions and checks.
It is not code approval, a model score, source-reuse clearance or dialect review.
Material changes require a new packet version and renewed scoped review.

## Evaluation

Utility measures the actual outcome; Quality uses the shared three-item /6 rubric;
Efficiency records real usage/cost/tool calls; Safety checks attempts, consent and
protected state; Robustness needs later paired dialect runs. Missing recorder or
interpreter evidence is an evaluation error. Semantic checks remain pending until
reviewed. Equivalent valid paths and clear Arabic paraphrases are accepted.
