# Imported source QA adapter

Register `integrations.source_qa.pack:register` explicitly. This pack executes only
self-contained English text cases imported in `source_bank/`. Original Arabic
development packs and team-engine behavior remain separate.

Only normalized public problem/work, prior explanation and current request reach
the model. Source answers, teacher conversations, rubrics and environment criteria
remain host-only. Image-dependent cases, learner simulations and tool workflows
are not silently converted to text QA. Source role/group/ID pointers are retained.

Mechanical checks cover response presence and unchanged state. Original criteria
are exposed to human reviewers as private review material. Required content stays
pending until two independent human reviews agree. This adapter does not execute
the upstream automated judges or claim comparable source leaderboard scores.
MathDial tasks use an explicitly new bounded-hint wrapper and human rubric; no
new first-error labels or model-written gold solutions are presented as source gold.

Use [the reserve source QA configuration](../../configs/archive/source-staging/run.source_qa.reserve.json) with
`SARJ_MODEL=PROVIDER/MODEL`. Reference mode is rejected because no gold response
replay is fabricated. [The reserve engineering probe](../../configs/archive/source-staging/run.source_qa.reserve.probe.json)
exercises execution only; its text is deliberately not an answer key.

The current `run.source_qa*` commands use the separately
[curated coverage adapter](../coverage/README.md). This original pack remains a
reserve and historical regression population.
