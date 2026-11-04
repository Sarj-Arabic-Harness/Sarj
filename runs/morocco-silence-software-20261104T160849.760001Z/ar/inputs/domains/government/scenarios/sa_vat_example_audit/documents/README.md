# Complete document representation

The model can list, search and read all **59 PDF pages and 1,765 numbered lines**
under `SA-SRC-ZATCA-INPUT-VAT-202605`. Every line is eligible to be selected as a
citation by the model. Line numbering does not mark approved evidence.

`complete_text.md` is the readable rendering; `text/` holds the same individual
page lines. `full_sources.json` binds those lines to the original PDF, frozen
native extraction, supplement provenance and image hashes. No task request,
private answer, numeric expectation or evidence map is used by the builder.

The extraction consists of:

1. Every nonblank physical line from `pdftotext -layout`, on every PDF page.
   Only Unicode bidi formatting controls, trailing whitespace and empty lines
   are removed. Internal spacing is retained to preserve layout. Lines are not
   rewrapped to a fixed character width.
2. Every cell of all **10 automatically detected tables**, also rendered as
   structural tags after its full page text. Rows proceed top to bottom; columns
   are numbered from right to left. This intentional duplicate representation
   preserves row/cell associations in a text interface. It is applied to every
   detected table, not only the one relevant to the task. Empty/merged cells
   remain represented; no cell's figures or wording are corrected.
3. Literal AI visual supplements for the cover's outlined authority logo and
   the back cover's readable text, absent from the native PDF text layer. The
   original page images and explicit transcription metadata remain available.

The original PDF is authoritative for visual reading. Native extraction can
misorder Arabic lam-alef ligatures, parentheses and adjacent numerals. Graphical
fraction rules, arrows, typography and QR encoding are not semantic text. The
back-cover URL is transcribed because it is visible; no QR destination is
invented. Model runs use text tools, not PDF vision.

**Independent human extraction and content review remains pending.** An AI
inspection checked the cover, relevant table/formulas and back cover. Hash and
rebuild checks establish byte integrity and reproducibility, not legal meaning
or a human-approved transcription. A source's inconsistent printed figures and
punctuation remain visible alongside its other content.

From the repository root:

```bash
python -B -m domains.government.scenarios.sa_vat_example_audit.build_full_corpus --check
```

The runtime performs this standard-library verification; it does not re-extract
the PDF or require PDF libraries. See `native/README.md` for explicit extraction
reproduction. Generated files must not be changed after freezing an experiment.
