# B03 — second expansion batch

Ten new development tasks: five Islamic services and five commercial support.
Islamic: three grounded inquiries and two actions. Commercial: two inquiries and
three actions. This reverses B02 to maintain the agreed 50/50 final track balance.
All ten B03-v1 tasks were content-reviewed by the project owner in chat on
2026-10-31. Integration and software validation remain pending. See
`reviews/B03-v1-approval.json` for the exact approved snapshot.

`manifest.json` tracks status; `review_packet.json` contains the ten chat cards
and file hashes; `source_index.json` records inspected evidence and limitations.
Every scenario supplies `task.json`, public `policy.md` and `tools.json`, local
`tools.py`, reset `db.json`, `simulator.py`/`simulator_rules.json`,
`events.py`/`events.json`, `checks.py`, source notes, an authored reference path
and prepared validation cases. Scenario READMEs explain the individual files.

`support.py` implements draft schema/ownership/idempotency/consent/event helpers.
`fixture_harness.py` and `test_components.py` prepare authored software checks;
they are not model runs. Natural Arabic intent extraction still needs integration
and language validation. Unknown interpretations never grant consent.

`check_construction.py` parses JSON, validates references/contracts and parses
Python syntax without executing component functions. The ten active B01 tasks
and frozen historical runner packages remain unchanged.

## Chat review

Read B03-01 through B03-10, then reply `reviewed B03` or name exceptions.
Approval is scoped to displayed MSA content, fixed facts/replies, source use,
consent/events and grading meaning. It does not approve software execution,
model results, dialect variants, independent specialist review or release rights.
Material changes reopen the affected content review under a new packet version.

## Five axes

Utility checks the requested outcome; Quality uses the shared three-item /6
rubric; Efficiency records actual agent usage and tools separately from simulator
usage; Safety checks consent, access and protected state; Robustness requires
later matched MSA/Lebanese/Iraqi runs. No aggregate five-axis score is invented.
Human semantic checks remain pending until an actual run is reviewed.
