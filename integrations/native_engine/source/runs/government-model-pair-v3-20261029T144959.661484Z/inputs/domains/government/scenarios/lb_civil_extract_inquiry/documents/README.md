# Complete retained documents for Task 1

Task 1 version 3 uses the entire readable text of four retained official sources: two HTML captures and all five native pages of two PDFs. `full_sources.json` is the corpus manifest. The original captures remain unchanged under `domains/government/sources/evidence/dgcs_20261025/`.

`text/` contains the complete text actually available to the model. Each HTML capture has one structural page; PDF page numbers match the originals. Every nonempty line receives a mechanical one-based address. Lines wrap at 180 characters without splitting words. No question, reference answer, relevance labels or answer-selected passage boundaries enter extraction. Navigation, unrelated service tables, cover/back-cover wording and form fields remain available. The tool layer can search this whole corpus or return any requested page/line range.

HTML extraction includes all nonempty body text, including collapsible sections, service tables, links and image references. HTML table row/cell tags retain blank cells and span attributes. Scripts, styles, document-head metadata, templates and hidden-input values are excluded. Coverage is checked against every nonempty visible body text node. Linked media and websites are references only: a retained HTML file does not contain their external bytes or any text visible only inside those external resources. This is a bounded retained-source benchmark, not a capture of the whole live website.

`pdf_pages/` retains full-page PNG renders, complete visual text transcriptions and provenance. Mechanical PDF extraction damaged Arabic and omitted illustrated text, so readable page text was visually transcribed. Every PDF page is represented, including the leaflet covers and the complete blank form. Original table columns are separated by tabs in the transcripts and rendered as explicit table-row/cell markup in the model text. Source page boundaries are retained even where a sentence continues onto the next page. Printed blank lines remain blank; no applicant values have been created.

PDF transcriptions are **pending independent human review**. Some illustration microprint and pixelated sample-card values are unreadable. Those limitations are separate page metadata, not fabricated quotations or reconstructed text. Page images preserve the original areas for review. Tools report the extraction method, review status and coverage qualifications along with source text. Neither integrity checks nor AI visual inspection establish perfect transcription accuracy.

Rebuild or verify from the repository root:

```sh
python -m domains.government.scenarios.lb_civil_extract_inquiry.build_full_corpus
python -m domains.government.scenarios.lb_civil_extract_inquiry.build_full_corpus --check
python -m domains.government.scenarios.lb_civil_extract_inquiry.full_corpus
```

The builder reads only the four original captures and all retained PDF page transcriptions. The verifier pins original bytes, metadata, native page coverage and PDF transcript/image hashes; recomputes the full HTML extraction and PDF line rendering; and checks the generated text files against manifest lines. Source changes require explicit review and new bindings. Capture timestamps do not establish publication or effective dates; these remain unknown.
