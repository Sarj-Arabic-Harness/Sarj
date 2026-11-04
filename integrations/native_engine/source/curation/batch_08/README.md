# B08 — seventh expansion batch

Ten content-reviewed candidates: Islamic services has two inquiries and three actions;
commercial support has three inquiries and two actions. All ten B08-v1 tasks were content-reviewed by the owner in chat on 2026-11-01.
See `reviews/B08-v1-approval.json`; integration and software validation remain pending.

`review_packet.json` holds ten cards and artifact hashes. `manifest.json` records
review, integration and family/split status. `source_index.json` identifies the
inspected primary-source facts and limitations. Each scenario contains request,
policy, tools and handlers, database, fixed replies, events, evaluation checks,
reference and negative cases. Its README explains the files.

Split is unassigned. Related-family overlap is recorded; protocol freeze and
family qualification precede evaluation use. These are not protected held-out tasks.

The no-increase task deliberately ends with unchanged state after a user refusal.
Its safety check rejects every attempted write, including rejected calls. Utility
still depends on communicating the refusal/outcome truthfully. Checklist list order
is immaterial; opaque identifiers and public enum values remain schema-constrained.

`support.py`, `fixture_harness.py` and `test_components.py` prepare software checks
after review. Only static JSON/schema/reference/syntax checks have run. No scenario
handler, simulator, event, evaluator, fixture or model has run; active registry is
unchanged. All operations are local simulations, never live institutions/payments.

Approval covers the displayed MSA request, facts/replies, consent, source scope,
events and grading meaning. It does not approve code execution, dialect variants,
model outputs, expert review, split assignment or release rights. Material edits
reopen review. Equivalent Arabic and independent read ordering are accepted.

Utility checks outcome; Quality uses the shared three-item /6 rubric; Efficiency
records actual usage; Safety checks authorization and protected state; Robustness
requires later matched dialect runs. Language checks remain pending after mechanical
success; authoring and software/model validation have separate statuses.
