"""Explicit, task-independent extraction of every page and detected table.

This construction utility requires the recorded Poppler/PyMuPDF versions. The
runtime verifies the frozen extraction bytes; it does not require PDF libraries.
No question, reference answer, chosen page or numeric value controls extraction.
"""
import hashlib
import json
import math
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PDF = HERE / "evidence/zatca_input_tax_guide.pdf"
EXPECTED_PDF = "c3e6c41bf14f072f67cc11f2778a0c8fb7a143648daeb1bde9b8d8879c171014"
NATIVE = HERE / "documents/native"


def extract():
    import fitz
    if hashlib.sha256(PDF.read_bytes()).hexdigest() != EXPECTED_PDF:
        raise ValueError("The retained original PDF differs")
    version = subprocess.run(["pdftotext", "-v"], capture_output=True, text=True,
                             check=True).stderr.splitlines()[0]
    if version != "pdftotext version 25.03.0" or fitz.VersionBind != "1.26.6":
        raise ValueError("Use recorded pdftotext 25.03.0 and PyMuPDF 1.26.6")
    native = subprocess.check_output(["pdftotext", "-layout", "-enc", "UTF-8",
                                      str(PDF), "-"])
    text_pages = native.decode("utf-8").split("\f")
    if text_pages[-1].strip():
        raise ValueError("Expected trailing PDF page separator")
    text_pages.pop()
    pdf = fitz.open(PDF)
    if len(text_pages) != len(pdf):
        raise ValueError("PDF and extraction page counts differ")
    pages = []
    for number, page in enumerate(pdf, 1):
        tables = []
        for index, table in enumerate(page.find_tables().tables, 1):
            rows = []
            for row in table.rows:
                cells = []
                # Arabic document columns are serialized right to left. Every
                # detected cell is retained, including blank and merged cells.
                for bbox in reversed(row.cells):
                    if bbox is None:
                        cells.append(None)
                        continue
                    x0, y0, x1, y1 = bbox
                    crop = [math.floor(x0), math.floor(y0),
                            math.ceil(x1) - math.floor(x0),
                            math.ceil(y1) - math.floor(y0)]
                    command = ["pdftotext", "-f", str(number), "-l", str(number),
                               "-r", "72", "-x", str(crop[0]), "-y", str(crop[1]),
                               "-W", str(crop[2]), "-H", str(crop[3]),
                               "-layout", "-enc", "UTF-8", str(PDF), "-"]
                    cell = subprocess.check_output(command).decode("utf-8")
                    cells.append({"bbox_points": list(bbox), "crop_pixels_at_72dpi": crop,
                                  "text": cell})
                rows.append(cells)
            tables.append({"table": index, "bbox_points": list(table.bbox),
                           "columns": "right-to-left", "rows": rows})
        pages.append({"page": number, "native_text": text_pages[number - 1],
                      "tables": tables})
    result = {"schema_version": "1", "source_sha256": EXPECTED_PDF,
              "pdftotext_version": version, "pymupdf_version": fitz.VersionBind,
              "mupdf_version": fitz.VersionFitz,
              "native_text_command": "pdftotext -layout -enc UTF-8 ORIGINAL_PDF -",
              "table_method": "PyMuPDF Page.find_tables() defaults on every page; every detected cell cropped with pdftotext -layout at 72dpi; row cells serialized right-to-left",
              "pages": pages}
    return native, (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    native, structured = extract()
    for name, content in (("pdftotext-layout.txt", native), ("extraction.json", structured)):
        path = NATIVE / name
        if args.write:
            path.write_bytes(content)
        elif path.read_bytes() != content:
            raise ValueError("Frozen extraction differs: " + name)
    print(json.dumps({"status": "written" if args.write else "verified",
                      "native_sha256": hashlib.sha256(native).hexdigest(),
                      "extraction_sha256": hashlib.sha256(structured).hexdigest()}))
