# Retained DGCS identity evidence

These are actual official documents used for Task 4 design. HTML and PDF files are byte-identical copies of the retained captures; no unavailable document or source text was generated. The PNGs are full-page renders of those PDFs at 110 DPI, used to locate and review selected visual transcriptions. They are derived inspection evidence, not replacement government documents.

## Captures and provenance

| Retained file | Original official resource | Capture date (UTC) |
| --- | --- | --- |
| [Identity mechanism HTML](dgcs_id_mechanism.html) | [DGCS mechanism5](https://www.dgcs.gov.lb/arabic/application-mechanisms/mechanism5) | 2026-10-25 |
| [Identity-card HTML](dgcs_identity.html) | [DGCS identitycard](https://www.dgcs.gov.lb/arabic/identitycard) | 2026-10-25 |
| [Identification affidavit](dgcs_identification_affidavit.pdf) | [133File4.PDF](https://www.dgcs.gov.lb/ContentFiles/133File4.PDF?v=202610252135) | 2026-10-28 |
| [Card collection request](dgcs_identity_collection_request.pdf) | [112File4.pdf](https://www.dgcs.gov.lb/ContentFiles/112File4.pdf?v=202610252135) | 2026-10-28 |
| [Fingerprint-inability affidavit](dgcs_fingerprint_inability_affidavit.pdf) | [161File4.pdf](https://www.dgcs.gov.lb/ContentFiles/161File4.pdf?v=202610252135) | 2026-10-28 |
| [Fingerprint-verification request](dgcs_fingerprint_verification_request.pdf) | [162File4.pdf](https://www.dgcs.gov.lb/ContentFiles/162File4.pdf?v=202610252135) | 2026-10-28 |

The [source map](../source_map.json) records exact URLs, capture timestamps, byte counts, SHA-256 digests, original capture-metadata paths, DOM anchors and page-image bindings. The two HTML copies originate in [the first source audit](../../../../runs/government-source-audit-20261025T2135Z/lb_jo/). The four PDFs were retrieved through actual links in those retained HTML pages and are retained in [the Task 4 capture directory](../../../../runs/government-lb-identity-design-20261028T162456.078565Z/). Response headers and cookies were not retained for the new retrievals.

The earlier `/ContentFiles/150FilePath14.pdf` and `/ContentFiles/150FilePath24.pdf` fingerprint captures have the same bytes as the newly captured `161File4.pdf` and `162File4.pdf`, respectively. Their distinct URLs and capture dates remain explicit. A URL's query string, PDF creation date, copyright footer or capture timestamp does not establish legal effective precedence.

## Extraction and scope

The HTML map preserves complete lists for requirements and notes, the full workflow table with all three column associations, and the four actual form-link choices. Both duration cells are empty; neither is replaced with a synthetic deadline statement. Mechanism5's separate fingerprint-service section is preserved so its scope is not silently merged into ordinary lost-card preparation. The identitycard page's residual age restriction also remains visible alongside its other age wording.

Selected PDF quotations are **AI visual transcriptions pending human review**. Every quotation has a page number, normalized top-left bounding box, source PDF hash and retained page-image hash. Inspect the actual page renders:

- [Identification affidavit, page 1](dgcs_identification_affidavit.page1.png).
- [Collection request, page 1](dgcs_identity_collection_request.page1.png).
- [Fingerprint-inability affidavit, page 1](dgcs_fingerprint_inability_affidavit.page1.png).
- [Fingerprint-verification request, page 1](dgcs_fingerprint_verification_request.page1.png).

These are selected readable excerpts, not complete transcriptions. Decorative bullets and blank fields are not substituted with invented applicant values. An unclear word in a photo box is not transcribed. The identification form's witness heading is quoted without inferring a universal two-witness requirement for every route.

The identification form footer states a civil extract no older than **one year**, while the HTML requirements specify **six months**. The map preserves both; it does not choose an effective rule. Similarly, the HTML attachment list says an original loss report while the notes describe certified copies and allow the report or certified copy. These differences need scoped interpretation and human review.

The collection form explicitly concerns a **lost collection receipt**, not a lost identity card. The fingerprint forms concern their named service. None is labelled as a generic replacement application. Source availability and form selection must remain separate from case eligibility or completed official action.

## What the verifier establishes

From the repository root:

```bash
python3 docs/government/lb_identity_replacement/verify_sources.py
```

The verifier checks six original files against pinned hashes; derives nine complete HTML passages directly from the actual DOM; checks table columns, both empty duration cells and eight actual form links; verifies the four file-ID/source-ID associations; and checks the retained PDF images and twelve frozen visual-transcription records.

PDF integrity hashes and frozen transcription checks **do not prove that the transcription is accurate**. The verifier neither performs OCR nor substitutes generated text for missing evidence. Independent PDF/source interpretation, Arabic, current applicability and source-use review remain pending. Missing, changed or wrongly bound evidence is an error.

The source-map paths, DOM anchors, image paths, bounding boxes and construction notes are private evaluator metadata. Public tool projections may contain neutral source/file metadata, original passages, actual source links, table cells and explicit extraction/review status. They must not include private reference criteria or labels identifying a form as the task's expected answer.
