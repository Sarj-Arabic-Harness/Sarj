# Complete source representations

[complete_text.md](complete_text.md) and [../full_sources.json](../full_sources.json) expose the complete retained HTML body and all 17 PDF pages. Citation lines are neutral source positions, not selected supporting passages.

[transcriptions.json](transcriptions.json) preserves full readable visual transcriptions. [pdf_pages/](pdf_pages/) retains every full-page rendering; [text/](text/) holds mechanically generated text. Physical wrapping, decorative elongation and whitespace are normalized. All tables, unrelated annexes and blank fields remain; original pixels preserve layout and nonlexical marks. Tiny lettering within the circular page 14 national emblem is not guessed and is explicitly recorded as a legibility limit.

The HTML extractor honors the original base URL, preserves all body text nodes and links, and does not execute scripts or fetch linked resources. The builder uses no task, reference answer or private evidence map.

Human transcription/source review remains pending. Rebuild or verify from repository root:

```bash
python3 -B -m domains.government.scenarios.ma_municipal_silence_certification.build_full_corpus
python3 -B -m domains.government.scenarios.ma_municipal_silence_certification.build_full_corpus --check
```

The builder verifies pinned originals, full-page images, complete transcript and generic HTML extractor before writing derived files. Runtime verification needs only the standard library; PDF rendering software was used during construction only.
