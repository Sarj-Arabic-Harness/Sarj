# Complete Amman document corpus

[Complete numbered text](complete_text.md) and [full-page transcription inputs](transcriptions.json) cover both entire PDFs: ten pages and 251 neutral lines. Narratives, source tables and readable screenshot text are included without selecting answer-bearing passages. One tiny historical screenshot name value remains explicitly untranscribed; its label and original pixels are retained. No unreadable name is guessed.

[Page images](pdf_pages/README.md) are full-page renders of unchanged originals. [Derived text pages](text/README.md) and the corpus manifest are reproducible with `python3 -B -m domains.government.scenarios.jo_amman_demolition_preparation.build_full_corpus --check`. Verification uses pinned original/transcription/image bytes and the standard library; it does not prove transcription correctness. Human review remains pending.
