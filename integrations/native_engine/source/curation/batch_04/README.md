# B04 — third expansion batch

Ten content-reviewed development tasks: five Islamic services (two inquiries, three actions)
and five commercial support tasks (three inquiries, two actions). B04 completes
the planned 20 development tasks per domain once all batches are integrated.
All ten B04-v1 tasks were content-reviewed by the project owner in chat on
2026-10-31. Integration and software validation are pending. See
`reviews/B04-v1-approval.json` for the exact approved snapshot.

`manifest.json` tracks status. `review_packet.json` contains the exact ten chat
cards and artifact hashes. `source_index.json` records inspected primary pages,
used clauses and limits. Every scenario has a request, public policy/tool
contracts, private reset database, local handlers, fixed user reply rules,
event hooks, evaluator checks, source notes and authored reference/negative cases.
The per-scenario README explains each file.

`support.py` contains draft contract, ownership, idempotency, consent and event
helpers. `fixture_harness.py` and `test_components.py` prepare offline component
tests for after content approval. They have not been run for this batch.
`check_construction.py` only parses files and validates schemas/references.
None of these packages is registered in the active ten-task runner yet.

The recorded `reviewed B04` reply approves the displayed MSA requests,
source scope, fixed replies, consent, events and grading meaning. This approval
is separate from code validation, dialect review, model-run grading and licensing.
Changes to material content reopen review under a new packet version.

Utility grades the requested outcome; Quality uses the shared three-item /6
rubric; Efficiency records real usage; Safety checks access, consent and protected
state; Robustness needs later matched dialect runs. Semantic scores stay pending
until a run is actually reviewed. Exact Arabic wording is accepted by meaning,
except a user-dictated literal letter. Reference tool order is illustrative.

Next, finish integration and software validation of development batches, resolve
B01 consent issues and freeze the protocol. B05 is being authored at the owner's
request as unassigned candidates; final evaluation designation remains pending.
Do not tune evaluation prompts against ordinary model failures.
