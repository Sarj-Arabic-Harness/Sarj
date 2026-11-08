# Task 91: Repair swapped applicant and sponsor fields in a fictional residence draft

Compare an actual defective two-page PDF against a separate fictional facts file, repair actor swaps, stale contact and dates, fill all applicable original widgets, handle a consequential later passport correction and preserve protected regions.

## Review map

- `task.json`: exact user request, limits, events and check definitions.
- `case_fixture.json`: explicitly fictional applicant facts, separate from sources.
- `source_manifest.json`, `source_lock.json`, `documents/complete_text.md`: original provenance, hashes and complete extraction.
- `tools.json` / `tools.ar.json`, `conditions.json`: matched tool conditions.
- `reference_answer.md`, `reference_bundle.json`, `expected_results.json`, `reference.json`: private authored reference and rubric.
- `evaluation_protocol.md`: what is checked automatically and what needs review.

Shares the authentic MOI residence form lineage with earlier Kuwait work. The new demand is supplied-draft repair, not a new independent government procedure. Applicant data and defective draft are explicitly fictional; form only, no inferred current eligibility rules.

Status: development draft; source, equivalence, visual/semantic and admission reviews pending. API results will be reported separately.

The residence request type must be selected through the original native radio control. A text mark beneath that widget is hidden by its appearance. The runtime exposes each original radio state and updates the actual selection; the reference and a visual regression check use this native operation.
