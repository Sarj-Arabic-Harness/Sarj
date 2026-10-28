# Imported English QA pack

This is the original 332-case reserve. Use `run.source_qa.reserve*` to select it.
The current `run.source_qa*` commands select the [curated coverage pack](../coverage/README.md).

This separately selected pack contains self-contained English source cases from
MathDial, text-only TutorBench and TeachArena pedagogical judgment. The original
48 Arabic development cases remain in their existing packs. These new cases are
not certified Arabic translations or source-equivalent leaderboard evaluations.

`tasks.json` preserves source public inputs and private review criteria.
`manifest.json` registers the pack; `no_reference_responses.json` is deliberately
empty because no gold response is fabricated. `tools.json`/`db.json` are empty:
these selected rows require only a response, not a simulated business workflow.

Rebuild with `uv run --extra source-import python scripts/build_source_qa.py`.
Use the [explicit source QA plugin](../../integrations/source_qa/README.md).
The [source bank](../../source_bank/README.md) records originals, grouping,
licenses, hashes, images and readiness. No source evaluator code is executed.
