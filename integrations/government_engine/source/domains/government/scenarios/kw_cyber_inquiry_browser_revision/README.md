# Task 84: Revise incident intent and response preference in the actual MOI form

Use actual Arabic options and opaque native values, distinguish sender data from internal page controls, preserve incident facts while changing both intent and response preference, and verify real saved HTML/JSON rather than narrative completion.

## Review map

- `task.json`: exact user request, limits, events and check definitions.
- `case_fixture.json`: explicitly fictional applicant facts, separate from sources.
- `source_manifest.json`, `source_lock.json`, `documents/complete_text.md`: original provenance, hashes and complete extraction.
- `tools.json` / `tools.ar.json`, `conditions.json`: matched tool conditions.
- `reference_answer.md`, `reference_bundle.json`, `expected_results.json`, `reference.json`: private authored reference and rubric.
- `evaluation_protocol.md`: what is checked automatically and what needs review.

Retained static official HTML and available official CSS; clipped/internal fields remain part of the original DOM, not answer-selected candidates. External CDN CSS, scripts, government backend and submission are unavailable. Tests measure local native form interaction and intent correction; human complexity/admission review pending.

Status: development draft; source, equivalence, visual/semantic and admission reviews pending. API evidence is linked from the [task catalog](../../../../docs/government/tasks.md); frozen inputs and current task definitions are distinguished there.
