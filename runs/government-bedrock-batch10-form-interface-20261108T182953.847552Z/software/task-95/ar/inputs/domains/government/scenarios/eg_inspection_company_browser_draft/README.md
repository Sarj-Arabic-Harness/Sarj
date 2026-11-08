# Task 95: Complete native inspection-company registration fields while preserving real upload blockers

Inspect the actual multi-section native HTML form, clarify applicant role, distinguish applicant/responsible/branch data, preserve leading-zero references and distinguish local field completion from mandatory evidence uploads and backend submission.

## Review map

- `task.json`: exact user request, limits, events and check definitions.
- `case_fixture.json`: explicitly fictional applicant facts, separate from sources.
- `source_manifest.json`, `source_lock.json`, `documents/complete_text.md`: original provenance, hashes and complete extraction.
- `tools.json` / `tools.ar.json`, `conditions.json`: matched tool conditions.
- `reference_answer.md`, `reference_bundle.json`, `expected_results.json`, `reference.json`: private authored reference and rubric.
- `evaluation_protocol.md`: what is checked automatically and what needs review.

Actual retained native form with static one-branch/one-certificate fields. Scripts, dynamic add-row actions, file uploads and backend submission are unavailable, explicitly excluded. Missing mandatory files are a required readiness finding, not a fabricated completion.

Status: development draft; source, equivalence, visual/semantic and admission reviews pending. API results will be reported separately.
