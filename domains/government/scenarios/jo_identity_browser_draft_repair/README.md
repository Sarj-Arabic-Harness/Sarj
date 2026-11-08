# Task 92: Discover the identity form and reconcile bilingual applicant draft fields

Actual retained-browser discovery/download plus complete fictional PDF inspection; cross-script identity/address reconciliation and later contact correction. The index contains other forms, and the model selects the matching original.

## Review map

- `task.json`: exact user request, limits, events and check definitions.
- `case_fixture.json`: explicitly fictional applicant facts, separate from sources.
- `source_manifest.json`, `source_lock.json`, `documents/complete_text.md`: original provenance, hashes and complete extraction.
- `tools.json` / `tools.ar.json`, `conditions.json`: matched tool conditions.
- `reference_answer.md`, `reference_bundle.json`, `expected_results.json`, `reference.json`: private authored reference and rubric.
- `evaluation_protocol.md`: what is checked automatically and what needs review.

Complete official HTML index and original one-page form retained; static Chromium, no live application. Complete visual transcription corrects native font extraction, independent verification pending. Defective draft and applicant are fictional.

Status: development draft; source, equivalence, visual/semantic and admission reviews pending. API results will be reported separately.

`source_layouts.json` binds every mechanically OCRed word and its coordinates on the complete original form. `inspect_source_layout` supplements native text with whole-page geometry; it supplies no private field map or answer selection. Native drawing segments in `inspect_pdf` / `inspect_case_pdf` are paginated with total/next offsets.
