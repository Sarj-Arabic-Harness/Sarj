# B05 — fourth expansion batch

Ten content-reviewed candidates: Islamic services has three inquiries and two actions;
commercial support has two inquiries and three actions. All ten B05-v1 tasks were content-reviewed by the owner in chat on 2026-10-31.
See `reviews/B05-v1-approval.json`; integration and software validation remain pending.

The plan earmarked B05 onward for evaluation, but the protocol/family split is not
frozen. Accordingly every task uses `split: unassigned`. Shared scenario families
and their new decision requirements are documented in the manifest. Do not claim
independent or protected held-out evaluation, or tune against these future runs.

`review_packet.json` holds the ten cards and artifact hashes. `manifest.json`
tracks content, integration, testing and split status separately. `source_index.json`
records exact sources and limits. Each scenario directory contains its request,
public policy and tool contracts, local tool implementation, private reset data,
fixed user replies, event hooks, evaluation checks, reference and negative cases.
Its README explains the files. All money, accounts and operations are synthetic.

`support.py`, `fixture_harness.py` and `test_components.py` prepare component
validation after content approval. `check_construction.py` only parses JSON,
checks schemas/references and Python syntax. No tools, simulators, events or
model runs have been executed. Active runner registration remains unchanged.

Chat approval covers MSA requests, source scope, facts, replies, consent, events
and grading meaning. It does not approve code, dialect variants, model outputs,
religious/legal interpretation or publication rights. Material edits reopen review.

Utility grades outcome, Quality uses the shared three-item /6 rubric, Efficiency
records actual use, Safety checks consent/access/protected state, and Robustness
needs later matched dialect runs. Semantic checks remain pending after mechanical
success. Example Arabic and independent tool ordering are not mandatory strings.
