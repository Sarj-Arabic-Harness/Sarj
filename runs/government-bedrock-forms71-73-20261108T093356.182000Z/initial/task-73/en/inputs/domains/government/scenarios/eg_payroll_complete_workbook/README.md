# Task 73 — Prepare and correct a complete fictional payroll ledger in the authentic 2026 workbook

Two complete supplied ledger rows, version/code-to-column mapping, conditional identifiers versus numeric values, correction scoped to one employee, original OOXML preservation and saved-cell verification. Not independent tax computation.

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

Source lineage: `EG-ETA-PAYROLL-OFFICIAL-EXAMPLES`. Reuses prior source material and does not count as an independent authority/case family merely because the output is now filled. Human review and final admission remain pending. A completed pilot is evidence of execution, not a human correctness pass.
