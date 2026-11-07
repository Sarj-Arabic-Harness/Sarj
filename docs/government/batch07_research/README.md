# Batch 07 source qualification

[requests.json](requests.json) records original/final URLs, UTC capture time, response status, retained bytes and SHA 256, selection and rejection reasons. [fetch.py](fetch.py) captures explicitly listed public URLs once with the inherited proxy and TLS trust. A200 status alone is not evidence of a procedure. Rejected captures were never used to synthesize missing content.

The model sees only the documents listed in its package source_manifest.json. Discovery captures, unavailable pages and unrelated guides are not automatically exposed. Retained originals are in [resources/batch07](../../../domains/government/resources/batch07/README.md). Numbered research text derivatives were removed; complete_text.md and full_sources.json are the canonical reproducible task extracts.

HTML uses the complete body including navigation and all visible text. PDF layout extraction uses pdftotext-layout-enc UTF 8, NFKC and bidi-format-control normalization on every page. Images and graphical relationships remain in original PDFs; no screenshot-only rule is required.

Saudi donor rules are a three-page scan: all three pages were visually transcribed, without answer-selected omissions, into the retained page 1/page 2/page 3 text files. The source hash lock includes these files and the original PDF. Independent full transcription and legal review remain pending. Its 23-page user guide retains all native written instructions; embedded portal screenshots are explicitly marked untranscribed and are not required as evidence for field names, sample values or validation rules.

The Jordanian one-page family form and Egyptian worked-example physicalpages 13–14 were visually inspected for options, official fields, number alignment and published totals. Full independent extraction/Arabic/rights review is still required. Moroccan annex PDFs with broken Arabic font mappings were excluded instead of guessing their text.

No capture date is treated as an effective date. Official public availability does not establish redistribution rights. All packages remain development drafts.
