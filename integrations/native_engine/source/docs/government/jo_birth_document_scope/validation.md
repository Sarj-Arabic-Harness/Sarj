# Task 5 design validation

Validation date: 29 October 2026 (Asia/Beirut). This records construction checks for a source-mapped design. It does not record an executable Task 5, model run, human review or benchmark admission.

- Source verification reproduces **2 documents, 2 pages and 241 lines** from unchanged official captures and pinned full-page transcription/rendering inputs.
- The private evidence map contains **15 entries and 16 exact spans**, supporting all **8 criteria**. Every quotation and citation address resolves to the complete corpus.
- Arabic/English executable tool schemas match; independent linguistic equivalence remains pending.
- The authored reference contains **15 citation occurrences** and **3,450 characters**, within the proposed 6,000-character message limit. It is an example, not an API answer or proof of prior observation.
- Five in-memory validator probes reject altered quotation text, missing criterion mapping, mismatched tool-language schemas, out-of-bounds citations and an unknown document. These verify the design validator, not the future runtime or task scorer.
- **19 task-evaluation cases are specified, not executed.** Runtime integration, actual tool replay and model execution are later stages.
- A clean export of **33 staged packet/dependency files** passes the design verifier without relying on untracked local resources.
- Repository construction/link validation passes. The archive verifier confirms all **7,358 existing evidence files** and **12 model-record/review-template digests** remain intact.
- Independent AI source/design inspection found no material factual discrepancy; one public-metadata specification mismatch was corrected to match the declared schemas. AI comparison of the full PDF transcript is not human verification.

Run the checks from the repository root:

```bash
python3 docs/government/jo_birth_document_scope/verify_sources.py --check
python3 docs/government/jo_birth_document_scope/validate_design.py
python3 scripts/validate.py
```

The machine-readable [record](validation.json) preserves the actual results and input hashes. No historical run files or current task runtime files were changed. Source/Arabic/transcription review, current applicability, redistribution, independent solvability, tool equivalence and formal run grading remain pending.
