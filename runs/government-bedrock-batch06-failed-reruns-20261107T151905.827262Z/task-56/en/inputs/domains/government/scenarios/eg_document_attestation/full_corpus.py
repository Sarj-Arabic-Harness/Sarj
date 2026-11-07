"""Complete Egyptian MFA retained HTML; extraction never reads private answers."""
import hashlib
import json
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
MANIFEST = PACKAGE / "full_sources.json"
EXTRACTOR = ROOT / "domains/government/scenarios/lb_civil_extract_inquiry/full_corpus.py"
EXTRACTOR_SHA256 = "8ed4c1a864fee9341dd5b4e124aeda7c7bec19c9c9935e111bf1da9205fdfb99"
SOURCE_SHA256 = "5583285f1383722554f4db83c35c682912ceca86b7a983fea7949a75c39354d5"
SOURCE_BYTES = 112802
SOURCE_PATH = PACKAGE / "evidence/mfa_auth_20261025.html"
SOURCE_URL = "https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def build(write=False):
    if digest(EXTRACTOR.read_bytes()) != EXTRACTOR_SHA256:
        raise ValueError("Pinned generic extractor differs")
    from domains.government.scenarios.lb_civil_extract_inquiry.full_corpus import (
        extract_html, HTML_COVERAGE_NOTES, HTML_METHOD, LINE_WIDTH,
    )
    raw = SOURCE_PATH.read_bytes()
    if len(raw) != SOURCE_BYTES or digest(raw) != SOURCE_SHA256:
        raise ValueError("Retained Egyptian MFA capture failed integrity verification")
    lines, coverage = extract_html(raw.decode("utf-8-sig"), SOURCE_URL)
    text_path = PACKAGE / "documents/text/mfa_auth_20261025.page1.txt"
    text_bytes = ("\n".join(lines) + "\n").encode("utf-8")
    corpus = {"schema_version": "1", "line_width": LINE_WIDTH, "documents": [{
        "document_id": "EG-MFA-AUTH", "title": "اجراءات التعامل مع مكاتب التصديقات",
        "authority": "وزارة الخارجية المصرية", "url": SOURCE_URL,
        "media_type": "text/html", "language": "ar",
        "captured_at_utc": "2026-10-25T21:50:46.086388+00:00",
        "publication_date": None, "effective_from": None, "effective_until": None,
        "independent_source_review": "pending",
        "original": {"path": relative(SOURCE_PATH), "sha256": SOURCE_SHA256, "bytes": SOURCE_BYTES},
        "pages": [{"page": 1, "derived_text_path": relative(text_path),
                   "sha256": digest(text_bytes), "lines": lines,
                   "extraction_method": HTML_METHOD, "human_review_pending": False,
                   "human_review_pending_scope": "HTML is mechanically extracted; independent source-content and Arabic review remain pending.",
                   "coverage": coverage, "coverage_notes": list(HTML_COVERAGE_NOTES)}],
    }]}
    outputs = {text_path: text_bytes,
               MANIFEST: (json.dumps(corpus, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
               PACKAGE / "document_catalog.json": b'{\n  "document_ids": [\n    "EG-MFA-AUTH"\n  ]\n}\n'}
    readable = ["# Complete retained MFA page", "", "All retained body text, tables, links and media references have neutral line addresses. This is not a list of approved evidence.", "", "Original: <" + SOURCE_URL + ">", "", "## EG-MFA-AUTH — page 1", "", "```text"]
    readable += ["L" + str(i) + ": " + line for i, line in enumerate(lines, 1)]
    readable += ["```", ""]
    outputs[PACKAGE / "documents/complete_text.md"] = "\n".join(readable).encode("utf-8")
    for path, data in outputs.items():
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        elif not path.exists() or path.read_bytes() != data:
            raise ValueError("Generated complete corpus differs: " + relative(path))
    return {"status": "verified", "documents": 1, "pages": 1, "lines": len(lines),
            "coverage": coverage, "full_sources_sha256": digest(outputs[MANIFEST]),
            "original_source_hash_verified": True, "independent_human_review": False}


def load_verified_corpus():
    try:
        build(write=False)
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RuntimeError("Egyptian retained-source integrity failure: " + str(exc)) from exc
