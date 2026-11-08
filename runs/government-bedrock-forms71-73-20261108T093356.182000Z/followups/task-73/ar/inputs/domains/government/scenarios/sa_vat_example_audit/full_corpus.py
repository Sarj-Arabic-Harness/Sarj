"""Verify/rebuild all 59 retained PDF pages without a question or answer map.

Runtime verification uses only the standard library and frozen extraction bytes.
Re-extracting the PDF is an explicit construction operation in rebuild_native.py.
Integrity reproducibility does not establish Arabic/transcription correctness.
"""
import hashlib
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = HERE / "full_sources.json"
DOCUMENT_ID = "SA-SRC-ZATCA-INPUT-VAT-202605"
URL = "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/Guideline-on-Input-Tax-Deduction-under-VAT-Provisions.pdf"
ARCHIVE = "runs/government-source-audit-round2-20261025T220319Z/sa"
PINNED = {
    "evidence/zatca_input_tax_guide.pdf": ("c3e6c41bf14f072f67cc11f2778a0c8fb7a143648daeb1bde9b8d8879c171014", 891662),
    "evidence/zatca_guidelines_catalog.json": ("4760f594e30345c3996dc26024cc6e015f090ce682cf5dc666059a638c54aa78", 113768),
    "documents/native/pdftotext-layout.txt": ("b32d6408af90185357c0c5d8d91811d2bf99085c9146e977a9910c5055e0339d", 275961),
    "documents/native/extraction.json": ("237fed0c2e86054458ddaaf72829fd8d38c1659e6a63265ac6f1fa80f79459f8", 347796),
    "documents/native/visual_supplements.json": ("18a73c701dce820ac2f1967992b0cd22c21ddf1f34c035495d8a5d7414073034", 1017),
    "rebuild_native.py": ("1e637f5c2a4e65a6822ef5b94c1b6608deeb35a7f16f05391ac16b5570e995eb", 4443),
    "documents/pdf_pages/page1.png": ("71f4ad5b39c4241308621fa9d221bd2c19582348f4a30f6132a907616c4f4b55", 344733),
    "documents/pdf_pages/page43.png": ("eb04344384a9f1333f46f084ad68de3567ada8d5dd460dc11bae9387276d126d", 143964),
    "documents/pdf_pages/page44.png": ("6e547a1e8d728281f0f556e821a985a1bf3c3219c3d6614f9eb5b65ba659f982", 143341),
    "documents/pdf_pages/page59.png": ("eeb5c94e2a4d641f7aaaaeabd883b1c6e71cc3185fa543b110400f214247c934", 19998),
}
BIDI_CONTROLS = str.maketrans("", "", "\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")
METHOD = "complete_native_PDF_layout_plus_all_detected_table_cells_and_declared_visual_text_supplements"
COMMON_NOTES = [
    "All native PDF text on this page is retained in physical line order, including headings, examples, footnotes and printed page numbers. Only blank lines, trailing whitespace and Unicode bidi formatting controls are removed; internal layout spaces remain.",
    "Every automatically detected table is additionally rendered as table/row/cell tags after the full native page text. This repeats table text to preserve row/cell associations; columns are numbered right-to-left. No table or row is selected using the task or answer.",
    "Native extraction can reorder Arabic lam-alef ligatures, parentheses and adjacent numerals. The original PDF remains authoritative for visual reading. Printed figures, source inconsistencies and malformed punctuation are preserved, not repaired.",
    "Fractions and figures retain their extracted physical layout; graphical rules, colors, pictures and QR encoding are not converted into invented semantic text. This is a text interface, not a PDF-vision interface.",
    "Extraction and source-content review by an independent human remain pending. Capture/publication dates do not establish current legal applicability.",
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def serialized(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def pinned_inputs():
    result = {}
    for name, (expected, size) in PINNED.items():
        raw = (HERE / name).read_bytes()
        if len(raw) != size or digest(raw) != expected:
            raise ValueError("Retained input differs: " + relative(HERE / name))
        result[name] = raw
    return result


def page_lines(native_page, supplement=None):
    """Global, content-independent serialization; not an evidence selection."""
    lines = [line.translate(BIDI_CONTROLS).rstrip()
             for line in native_page["native_text"].splitlines()
             if line.translate(BIDI_CONTROLS).strip()]
    for table in native_page["tables"]:
        lines.append('<table index="' + str(table["table"]) + '" columns="right-to-left" representation="additional-native-cell-layout">')
        for row_index, row in enumerate(table["rows"], 1):
            lines.append('<tr row="' + str(row_index) + '">')
            for column, cell in enumerate(row, 1):
                if cell is None:
                    lines.append('<td column="' + str(column) + '" merged="true"></td>')
                else:
                    value = " ".join(cell["text"].translate(BIDI_CONTROLS).split())
                    lines.append('<td column="' + str(column) + '">' + html.escape(value) + '</td>')
            lines.append("</tr>")
        lines.append("</table>")
    if supplement:
        lines.extend(supplement["lines"])
    return lines


def build(write=False):
    inputs = pinned_inputs()
    extraction = json.loads(inputs["documents/native/extraction.json"])
    supplements = json.loads(inputs["documents/native/visual_supplements.json"])
    supplements = {entry["page"]: entry for entry in supplements["pages"]}
    raw_pages = inputs["documents/native/pdftotext-layout.txt"].decode("utf-8").split("\f")
    if (len(extraction["pages"]) != 59 or len(raw_pages) != 60 or raw_pages[-1].strip()
            or [p["page"] for p in extraction["pages"]] != list(range(1, 60))
            or extraction["source_sha256"] != PINNED["evidence/zatca_input_tax_guide.pdf"][0]):
        raise ValueError("Complete PDF extraction page/source binding differs")
    original = HERE / "evidence/zatca_input_tax_guide.pdf"
    document = {
        "document_id": DOCUMENT_ID,
        "title": "الدليل الإرشادي لخصم ضريبة المدخلات وفق أحكام ضريبة القيمة المضافة؛ النسخة الثالثة، مايو 2026",
        "url": URL, "media_type": "application/pdf",
        "captured_at_utc": "2026-10-25T21:52:06.824913+00:00",
        "authority": "Saudi Zakat, Tax and Customs Authority",
        "language": "ar", "publication_date": "2026-05",
        "publication_date_precision": "month; third-edition cover",
        "effective_from": None, "effective_until": None,
        "independent_source_review": "pending",
        "original": {"path": relative(original), "sha256": PINNED["evidence/zatca_input_tax_guide.pdf"][0],
                     "bytes": 891662, "archive_path": ARCHIVE + "/zatca_input_tax_guide.pdf"},
        "pages": [],
    }
    outputs = {}
    for page in extraction["pages"]:
        number = page["page"]
        if page["native_text"] != raw_pages[number - 1]:
            raise ValueError("Native page extraction disagrees with full original extraction")
        supplement = supplements.get(number)
        lines = page_lines(page, supplement)
        text = ("\n".join(lines) + "\n").encode("utf-8")
        text_path = HERE / ("documents/text/zatca_input_tax_guide.page" + str(number) + ".txt")
        record = {
            "page": number, "derived_text_path": relative(text_path),
            "sha256": digest(text), "lines": lines,
            "extraction_method": METHOD, "human_review_pending": True,
            "coverage": {"native_nonblank_lines": sum(bool(line.strip()) for line in page["native_text"].splitlines()),
                         "detected_tables": len(page["tables"]),
                         "table_rows": sum(len(t["rows"]) for t in page["tables"]),
                         "table_cells_including_merged": sum(len(r) for t in page["tables"] for r in t["rows"]),
                         "visual_supplement_lines": len(supplement["lines"]) if supplement else 0},
            "coverage_notes": list(COMMON_NOTES),
            "native_extraction_path": relative(HERE / "documents/native/extraction.json"),
            "native_extraction_sha256": PINNED["documents/native/extraction.json"][0],
        }
        if supplement:
            record["coverage_notes"].append("AI visual transcription supplements readable vector/logo text missing from the native layer: " + supplement["position"] + ". This is a transcription, not an official text edition.")
            record["visual_supplement"] = supplement
        image_name = "documents/pdf_pages/page" + str(number) + ".png"
        if image_name in PINNED:
            record.update(image_path=relative(HERE / image_name), image_sha256=PINNED[image_name][0])
        document["pages"].append(record)
        outputs[text_path] = text
    corpus = {"schema_version": "1", "line_width": None,
              "line_segmentation": "whole nonblank native physical lines; additional complete detected table cells; declared literal visual supplements",
              "documents": [document]}
    outputs[MANIFEST] = serialized(corpus)
    readable = ["# Complete source text with neutral line addresses", "",
                "All 59 original PDF pages are represented. Locations are not approved evidence. See extraction notes and original PDF for layout/Arabic limitations; human review is pending.", "",
                "## " + DOCUMENT_ID, "", document["title"], "", "Original source: <" + URL + ">", ""]
    for page in document["pages"]:
        readable.extend(["### Page " + str(page["page"]), "", "```text"])
        readable.extend("L" + str(i) + ": " + line for i, line in enumerate(page["lines"], 1))
        readable.extend(["```", ""])
    outputs[HERE / "documents/complete_text.md"] = ("\n".join(readable).rstrip() + "\n").encode("utf-8")
    for path, content in outputs.items():
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        elif not path.exists() or path.read_bytes() != content:
            raise ValueError("Generated corpus is missing or differs: " + relative(path))
    return {"status": "verified", "mode": "write" if write else "check",
            "documents": 1, "pages": 59,
            "lines": sum(len(p["lines"]) for p in document["pages"]),
            "tables": sum(p["coverage"]["detected_tables"] for p in document["pages"]),
            "document_line_counts": {DOCUMENT_ID: sum(len(p["lines"]) for p in document["pages"])},
            "page_line_counts": [len(p["lines"]) for p in document["pages"]],
            "full_sources_sha256": digest(outputs[MANIFEST]),
            "recorded_original_hashes_verified": True,
            "pdf_extraction_human_review": "pending", "runtime_pdf_dependencies": False}


def load_verified_corpus():
    try:
        build(write=False)
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RuntimeError("Saudi retained-source integrity failure: " + str(exc)) from exc
