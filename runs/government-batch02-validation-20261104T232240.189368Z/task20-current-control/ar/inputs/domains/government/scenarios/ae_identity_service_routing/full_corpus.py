"""Reproduce every retained UAE HTML body with neutral DOM category boundaries.

Source selection and extraction never consult the task, answer or private map.
All dropdown values are preserved; any element whose class matches a dropdown
value is surrounded by exact original tag/class markers. This keeps the page's
category scope without an answer-specific list of categories or sections.
"""
import hashlib
from html import escape
import json
from pathlib import Path
from domains.government.scenarios.lb_civil_extract_inquiry import full_corpus as html

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
MANIFEST = PACKAGE / "full_sources.json"
EXTRACTOR = Path(html.__file__)
EXTRACTOR_SHA256 = "8ed4c1a864fee9341dd5b4e124aeda7c7bec19c9c9935e111bf1da9205fdfb99"
SOURCES = [{'document_id': 'AE-SRC-UAE-IDENTITY', 'title': 'بطاقة الهوية الإماراتية | المنصة الرسمية لحكومة الإمارات العربية المتحدة', 'url': 'https://u.ae/ar/information-and-services/visa-and-emirates-id/emirates-id', 'authority': 'Official UAE government portal u.ae', 'language': 'ar', 'captured_at_utc': '2026-10-25T21:51:30.626725+00:00', 'filename': 'uae_emirates_id_20261025.html', 'bytes': 98063, 'sha256': '22b855862e7492e234a294805341680fdf24d5befb68f85fde6e0da9d5a6ae17', 'archive_path': 'runs/government-source-audit-round2-20261025T220319Z/ae/uae_emirates_id.html'}, {'document_id': 'AE-SRC-ICP-ID-REPLACEMENT', 'title': 'إصدار بطاقة هوية بدل فاقد / بدل تالف', 'url': 'https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b', 'authority': 'Federal Authority for Identity, Citizenship, Customs and Port Security (ICP)', 'language': 'ar', 'captured_at_utc': '2026-10-25T21:51:30.628567+00:00', 'filename': 'icp_replacement_20261025.html', 'bytes': 616068, 'sha256': '83102e702164144ef90186669ce8604200fba5c85e8164985699dd3e0f1c8fef', 'archive_path': 'runs/government-source-audit-round2-20261025T220319Z/ae/icp_replacement.html'}, {'document_id': 'AE-SRC-ICP-ID-RENEWAL', 'title': 'تجديد بطاقة الهوية', 'url': 'https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d', 'authority': 'Federal Authority for Identity, Citizenship, Customs and Port Security (ICP)', 'language': 'ar', 'captured_at_utc': '2026-10-25T21:51:30.629073+00:00', 'filename': 'icp_renewal_20261025.html', 'bytes': 624468, 'sha256': '93c5d607c538e1c31b69efba4377a3cc9219230c4312950c8f9b1931ff8609ef', 'archive_path': 'runs/government-source-audit-round2-20261025T220319Z/ae/icp_renewal.html'}]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def extract_complete_html(raw, url):
    # First verify full original body-text coverage using the shared renderer.
    _, coverage = html.extract_html(raw, url)
    parser = html.FullHTML()
    parser.feed(raw)
    parser.close()
    body = next((n for n in html.walk(parser.root) if n.tag == "body"), parser.root)
    options = [n for n in html.walk(body) if n.tag == "option" and n.attrs.get("value")]
    values = {n.attrs["value"] for n in options}
    scope_count = 0

    def serialize(node):
        nonlocal scope_count
        if isinstance(node, str):
            return escape(node, quote=False)
        if html._hidden(node):
            return ""
        attributes = "".join(" " + k + '="' + escape(v or "", quote=True) + '"'
                             for k, v in node.attrs.items())
        opening = "<" + node.tag + attributes + ">" if node.tag != "root" else ""
        closing = "</" + node.tag + ">" if node.tag not in html.VOID | {"root"} else ""
        content = "".join(serialize(child) for child in node.children)
        if node.tag == "option" and node.attrs.get("value"):
            # Exact option value plus complete label; no inferred category name.
            content = escape('<option value="' + node.attrs['value'] + '">') + content + escape('</option>')
            content = "<div>" + content + "</div>"
        if values.intersection(node.attrs.get("class", "").split()):
            scope_count += 1
            marker = "<" + node.tag + ' class="' + node.attrs['class'] + '">'
            content = "<div>" + escape(marker) + "</div>" + content + "<div>" + escape(closing) + "</div>"
        return opening + content + closing

    lines, _ = html.extract_html(serialize(body), url)
    coverage.update(dropdown_options_preserved=len(options), category_scope_elements_preserved=scope_count)
    return lines, coverage


def build(write=False):
    if digest(EXTRACTOR.read_bytes()) != EXTRACTOR_SHA256:
        raise ValueError("Shared generic renderer changed; review line addresses before rebuilding")
    corpus = {"schema_version": "1", "line_width": html.LINE_WIDTH, "documents": []}
    outputs = {}
    for source in SOURCES:
        original = PACKAGE / "evidence" / source["filename"]
        raw = original.read_bytes()
        if len(raw) != source["bytes"] or digest(raw) != source["sha256"]:
            raise ValueError("Retained evidence changed: " + source["document_id"])
        lines, coverage = extract_complete_html(raw.decode("utf-8-sig"), source["url"])
        text_path = PACKAGE / "documents/text" / (original.stem + ".page1.txt")
        text = ("\n".join(lines) + "\n").encode("utf-8")
        page = {"page": 1, "derived_text_path": relative(text_path), "sha256": digest(text),
                "lines": lines, "extraction_method": html.HTML_METHOD + "_with_neutral_dropdown_class_scope_markers",
                "human_review_pending": False,
                "human_review_pending_scope": "No visual transcription; independent source-content and category-scope review remain pending.",
                "coverage": coverage, "coverage_notes": list(html.HTML_COVERAGE_NOTES) + [
                    "Dropdown option values and original opening/closing tag/class markers preserve every matching DOM scope; these are mechanical source-structure annotations, not authored service labels or selected answer passages.",
                    "All category branches are retained, including branches hidden by the live page's selector. External scripts are not executed."]}
        document = {k:source[k] for k in ("document_id", "title", "url", "authority", "language", "captured_at_utc")}
        document.update(media_type="text/html", publication_date=None, effective_from=None, effective_until=None,
                        independent_source_review="pending",
                        original={"path":relative(original), "sha256":source["sha256"], "bytes":source["bytes"], "archive_path":source["archive_path"]},
                        pages=[page])
        corpus["documents"].append(document)
        outputs[text_path] = text
    outputs[MANIFEST] = (json.dumps(corpus, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    readable = ["# Complete retained UAE source text", "", "Generated from full original HTML bodies; page/line locations are not an approved evidence list.", ""]
    for document in corpus["documents"]:
        readable += ["## " + document["document_id"], "", document["title"], "", "Original source: <" + document["url"] + ">", "", "### Page 1", "", "```text"]
        readable += ["L" + str(i) + ": " + line for i,line in enumerate(document["pages"][0]["lines"],1)]
        readable += ["```", ""]
    outputs[PACKAGE / "documents/complete_text.md"] = ("\n".join(readable)).encode("utf-8")
    for path, content in outputs.items():
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        elif not path.is_file() or path.read_bytes() != content:
            raise ValueError("Generated corpus missing or changed: " + relative(path))
    return {"status":"verified", "documents":len(corpus["documents"]), "pages":3,
            "document_line_counts":{d["document_id"]:len(d["pages"][0]["lines"]) for d in corpus["documents"]},
            "lines":sum(len(d["pages"][0]["lines"]) for d in corpus["documents"]),
            "full_sources_sha256":digest(outputs[MANIFEST]), "independent_human_review":False}


def load_verified_corpus():
    try:
        build(write=False)
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RuntimeError("UAE retained-source integrity failure: " + str(exc)) from exc
