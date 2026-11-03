# Complete retained text and PDF page

The HTML text is mechanically extracted from the entire captured body, including navigation, all service-table rows, footer material, links and image references. It is not restricted to answer-bearing sections. The original HTML remains in [evidence](../evidence/README.md).

The one-page PDF has a complete AI visual transcription, pending independent human comparison with the original PDF and full-page render. All visible headings, field labels, options, notes and official-use sections are represented. Blank values remain empty. The transcript serializes table cells right-to-left with tabs, normalizes the layout of blank dotted lines and date separators, and uses `□` for printed unchecked boxes. It is a text representation, not a fillable replica or pixel-preserving reconstruction. Subtle orthography and diacritics require human review. No unreadable administrative clause was silently replaced with invented text.

`text/*.txt` are the generated line-addressable pages. In [complete_text.md](complete_text.md), `L1`, `L2`, etc. identify every generated line for review. These are neutral mechanical addresses, not approved citation selections. The future model may search/read any line; private reference annotations must not enter the tool payload.

Only the original two captured resources are included. Linked webpages, images, other forms and dynamic website functions are references, not silently fetched content. This corpus tests text retrieval; it does not supply PDF vision tools.

See [verify_sources.py](../verify_sources.py) for reproducibility and integrity checks. Hashes establish unchanged bytes, not transcription accuracy or current law.
