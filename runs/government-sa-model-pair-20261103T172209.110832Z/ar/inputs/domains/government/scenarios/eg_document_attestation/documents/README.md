# Complete retained Egyptian MFA document

[complete_text.md](complete_text.md) and [text/](text/) contain the complete mechanically extracted retained HTML body, including navigation, every table, links and image references. The original byte-preserved capture remains in [evidence/](../evidence/). External linked resources are references only; their content is not fabricated or fetched by this extraction.

The pinned generic extractor used by Tasks 1 and 5 assigns neutral page/line addresses independently of the task, private references and expected answer. The 172 lines cover all 193 nonempty body text nodes, 8 tables, 46 rows and 85 cells. The model can read or search any part and select its own citation ranges. These files are derived text, not a government-authored transcription or a set of approved evidence passages.

Verify reproducibility from the repository root:

```bash
python3 -m domains.government.scenarios.eg_document_attestation.build_full_corpus --check
```

Source interpretation, current applicability, redistribution and independent Arabic/source review remain pending. Hash verification establishes preservation, not semantic correctness.
