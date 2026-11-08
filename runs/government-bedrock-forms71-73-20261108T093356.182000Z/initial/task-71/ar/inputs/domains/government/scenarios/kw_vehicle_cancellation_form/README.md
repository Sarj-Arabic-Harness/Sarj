# Task 71 — Complete and correct the original Kuwait vehicle-cancellation PDF

Original native PDF widgets, date/default reconciliation, insurance correction, preserved government-only areas and saved-file verification.

Official forms and instructions are original retained bytes. [Case inputs](case_fixture.json) are explicitly fictional, authorized by the task owner on 2026-11-08. They are not real applicants, fabricated government documents or official responses. The [task](task.json) asks for a local unsigned training draft and a correction, with actual saved-file verification. Government-only fields and signatures remain blank. This does not establish eligibility, tax correctness or acceptance.

```mermaid
flowchart LR
  A[Read complete official form and fictional case] --> B[Map fields, types and conditional blanks]
  B --> C[Save first complete local draft]
  C --> D[Receive finite case correction]
  D --> E[Save corrected complete draft]
  E --> F[Inspect actual saved fields]
  F --> G[Automatic artifact checks and human semantic/visual review]
```

[Source provenance](source_manifest.json) · [Complete text](documents/complete_text.md) · [Exact expected fields, private](expected_results.json) · [Authored example, private](reference_answer.md) · [Authored operations, private](reference_bundle.json) · [Evaluation](evaluation_protocol.md) · [Tool languages](conditions.json).

Source lineage: `KW-MOI-VEHICLE-EXPORT`. Reuses prior source material and does not count as an independent authority/case family merely because the output is now filled. Human review and final admission remain pending. A completed pilot is evidence of execution, not a human correctness pass.
