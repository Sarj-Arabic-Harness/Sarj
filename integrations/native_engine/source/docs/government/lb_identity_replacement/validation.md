# Task 4 design validation

Design/source checks pass. This is **not** runtime, API or human validation. The [machine-readable result](validation.json) is also retained in the [original design research directory](../../../runs/government-lb-identity-design-20261028T162456.078565Z/design_validation.json).

Run from the repository root:

```bash
python3 docs/government/lb_identity_replacement/verify_sources.py
python3 docs/government/lb_identity_replacement/validate_design.py
python3 scripts/validate.py
python3 scripts/verify_government_review_archive.py
```

The design validator checks six original documents, four importable PDF bindings, nine complete HTML passages, twelve frozen selected PDF quotations, four page-image bindings, two empty duration cells and eight HTML form-menu links. It projects all 21 passages into the proposed tool-return schemas, preserves ten original source links, excludes private construction metadata, and checks all five tool contracts across both languages. Empty workspace and incomplete-draft shapes are valid.

Seven isolated negative controls actually ran: altered HTML quotation, altered frozen PDF transcription, invented effective date, wrong file/source binding, changed original PDF bytes, private metadata in a public projection, and changed bilingual schema constraint. Each was rejected. No retained source file was changed by these controls.

The 20 cases in [evaluation_cases.json](evaluation_cases.json) are **proposed runtime/evaluation controls**. Their correctness criteria have been specified; packet creation, imports, replay, handler errors and model behavior are not implemented or tested by the design validator. Structural schema parity is not independent Arabic–English equivalence review. Frozen PDF quotations matching recorded hashes are not proof of accurate transcription.

An independent AI inspection of all four retained page images found no discrepancy in the selected quotations. Human verification of the scans, source interpretation/current applicability, Arabic, equivalence and task solvability remains pending. No new applicant record, government transaction, task-model API call, model-success score or human approval was created.
