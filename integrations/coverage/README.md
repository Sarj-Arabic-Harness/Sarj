# Curated local source integration

Register `integrations.coverage.pack:register` explicitly, using
[run.coverage.json](../../configs/archive/source-staging/run.coverage.json) or its
[engineering probe](../../configs/archive/source-staging/run.coverage.probe.json).
The familiar `run.source_qa*` configurations now select this curated pack.

This adapter verifies the frozen source/resource hashes and deterministic
selection, compares every compiled task with its source projection, and checks
source role/context policies. It rejects reference mode: no gold open-ended
response replay is fabricated. Image, conversation, coding and environment cases
remain outside this QA pack until their corresponding adapters are implemented.

Only current prompts, source role/context, source-designated public references
and supporting resources reach the evaluated model. Gold labels/spans, reference
answers intended for graders, source rubrics and curation features remain host-only.
Teacher assessment keys explicitly supplied as task inputs are public by design.

SemEval uses original three-way labels. SQuAD uses source answerability, normalized
exact match and token F1. Other content remains subject to evidence-cited human
review. Oxford's positive requirements and negative penalty conditions retain
their weights; a failed penalty-avoidance check incurs its original negative
weight. Weighted points remain null until independent human decisions are complete.
This is a human-review adaptation, not reproduction of source LLM-judge leaderboards.

Full task text and policies stay in ignored `runs/coverage-curated/`; source access
conditions and unresolved redistribution terms are preserved. A clone needs source
cache restoration before using this optional pack. The original Arabic packs and
team-engine integration remain independently runnable.
