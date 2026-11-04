# Frozen mechanical extraction and literal supplements

- `pdftotext-layout.txt`: complete UTF-8 output of
  `pdftotext -layout -enc UTF-8 ORIGINAL_PDF -`, including all 59 page separators.
- `extraction.json`: those exact page strings, plus every table detected by
  `PyMuPDF Page.find_tables()` with its defaults. Each cell retains its exact
  PDF bounding box, 72-dpi crop geometry, and `pdftotext -layout` crop output.
  All table columns are serialized right to left. The original complete page
  extraction remains present even if table detection misses a region.
- `visual_supplements.json`: AI visual transcription of readable outlined/logo
  text on pages 1 and 59 that has no native text representation. This adds no
  procedural or numeric explanation. Human verification remains pending.

Construction versions: Poppler `pdftotext 25.03.0`, PyMuPDF `1.26.6`, MuPDF
`1.26.11`. No OCR was used. All source bytes and intermediate output hashes are
pinned in `full_corpus.py`.

An explicit reproduction check requires those PDF tools:

```bash
python -B domains/government/scenarios/sa_vat_example_audit/rebuild_native.py
```

The command has no task-aware extraction branches. `--write` writes the native
extraction and is for construction only; changes require updating hashes and a
new experiment freeze. Normal tool calls and graders use standard-library hash
checks plus deterministic line serialization, with no PDF dependencies.
