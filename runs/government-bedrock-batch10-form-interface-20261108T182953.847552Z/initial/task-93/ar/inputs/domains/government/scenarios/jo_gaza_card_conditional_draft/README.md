# Task 93: Clarify request type and conditional household fields on the Gaza-resident card form

Inspect a separate case file, ask one consequential clarification covering procedure type and spouse identity, fill conditional form sections and preserve official-only duplicate identifiers; later household correction changes only relevant fields.

## Review map

- `task.json`: exact user request, limits, events and check definitions.
- `case_fixture.json`: explicitly fictional applicant facts, separate from sources.
- `source_manifest.json`, `source_lock.json`, `documents/complete_text.md`: original provenance, hashes and complete extraction.
- `tools.json` / `tools.ar.json`, `conditions.json`: matched tool conditions.
- `reference_answer.md`, `reference_bundle.json`, `expected_results.json`, `reference.json`: private authored reference and rubric.
- `evaluation_protocol.md`: what is checked automatically and what needs review.

Authentic form determines field meaning, not independent proof of legal entitlement. Fictional applicant has no proof documents. Full-page transcription preserves all printed fields; independent visual review pending.

Status: development draft; source, equivalence, visual/semantic and admission reviews pending. API results will be reported separately.

`source_layouts.json` binds every mechanically OCRed word and its coordinates on the complete original form. `inspect_source_layout` supplements native text with whole-page geometry; it supplies no private field map or answer selection. Native drawing segments in `inspect_pdf` / `inspect_case_pdf` are paginated with total/next offsets.
