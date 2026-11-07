# Tasks51–60: source qualification

[requests.json](requests.json) retains every actual fetch, including failed requests, redirects, discovery pages and unqualified responses. [fetch.py](fetch.py) downloads explicitly listed sources; it never generates replacement documents. Research-only text derivatives were removed after selection; complete model-readable text is in each package.

HTTP200 is not qualification. The Morocco consular page returned a rejection message; passport/CNIE and some Saudi entry points returned errors. A guessed Lebanese path led to a soft404. Some guessed Jordan/Saudi numeric service paths resolved to different services: document titles and contents, rather than provisional capture filenames, determined the final source identities. None of these rejected candidates supplies a task answer. Morocco remains a sourcing gap for this batch; no slot is filled with unsupported procedure content.

The Kuwait overseas-renewal page actually links to a PDF labelled replacement for a lost vehicle licence. Both original page and complete PDF are retained; Task52 requires identifying this mismatch. The Qatar medical-escort card contains a title/description discrepancy. UAE's certificate card explicitly describes precedence over an older guide. The Egyptian FAQ cover/footer differ in edition wording. These are observed source properties, not authored source errors.

PDF layout extraction uses Poppler `pdftotext -layout -enc UTF-8`, NFKC, and removal of bidirectional formatting controls. It preserves every page and complete native text, without selecting answer passages. This avoids the word-per-line output of the former native extractor on the Egyptian FAQ. Graphical material is retained in originals; no unextracted diagram is used to infer a rule. Both Kuwaiti forms, UAE guide physical pages53–54, and decision-critical Egyptian FAQ pages were visually checked during authoring. Independent full-page transcription, Arabic, current-law and redistribution review remain pending.

[Selected sources](../batch06_source_index.md) · [Construction and evaluation](../batch06.md)
