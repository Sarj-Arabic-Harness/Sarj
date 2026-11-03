#!/usr/bin/env python3
"""Verify real DGCS bytes, full HTML sections and frozen PDF transcription data.

HTML quotations/columns/links are checked against the actual retained DOM.
PDF hashes and page-image metadata establish preservation, not transcription
truth. PDF passage text is explicitly AI visual transcription pending review.
No network, OCR, model call or replacement source text is used here.
"""
from __future__ import annotations

import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
CAPTURES = {
    "LB-SRC-DGCS-ID-MECHANISM": {
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_id_mechanism.html",
        "bytes": 27959,
        "sha256": "6bd014446b66ccf02acb7339f23826612ac5da91ac58a73ee2c847d337b26980"
    },
    "LB-SRC-DGCS-IDENTITY": {
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identity.html",
        "bytes": 44857,
        "sha256": "0bf8de5e6233a914a28ee4319cf8a346fa71e95cd3d3523297f01c1e3542335f"
    },
    "LB-SRC-DGCS-IDENTIFICATION-FORM": {
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identification_affidavit.pdf",
        "bytes": 1628072,
        "sha256": "b7f762f43d20ca4462b3eb5d60a3a7272ad1da652c6e17150c5dcba1401b22ca"
    },
    "LB-SRC-DGCS-COLLECTION-FORM": {
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identity_collection_request.pdf",
        "bytes": 178532,
        "sha256": "cb4942845e0400688384aae3282006c57d2087ccf0d5293504dc4ed27b693463"
    },
    "LB-SRC-DGCS-FINGERPRINT-INABILITY-FORM": {
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_inability_affidavit.pdf",
        "bytes": 797973,
        "sha256": "4c12ba79862a192c7058a3d2c57da99d51e2f9490d233643938ecfb9bbe57e31"
    },
    "LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM": {
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_verification_request.pdf",
        "bytes": 241597,
        "sha256": "c361bb950ad448dfa88f840e0edc90edd181877360f31442144554d1f14c3e0a"
    }
}
PDF_IMAGES = {
    "LB-SRC-DGCS-IDENTIFICATION-FORM": {
        "page": 1,
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identification_affidavit.page1.png",
        "bytes": 225775,
        "sha256": "15a9b20b74857c9dfa9b2dd58169b6cb3f885592fb31ecccbbfb1242c71c8704",
        "pixel_dimensions": [
            910,
            1286
        ],
        "rendered_from_pdf_sha256": "b7f762f43d20ca4462b3eb5d60a3a7272ad1da652c6e17150c5dcba1401b22ca",
        "render_method": "pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing"
    },
    "LB-SRC-DGCS-COLLECTION-FORM": {
        "page": 1,
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identity_collection_request.page1.png",
        "bytes": 109339,
        "sha256": "39bc1b832543159e43096a13d4dfdfdf2c30e8792170454e1d29852779486400",
        "pixel_dimensions": [
            935,
            1210
        ],
        "rendered_from_pdf_sha256": "cb4942845e0400688384aae3282006c57d2087ccf0d5293504dc4ed27b693463",
        "render_method": "pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing"
    },
    "LB-SRC-DGCS-FINGERPRINT-INABILITY-FORM": {
        "page": 1,
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_inability_affidavit.page1.png",
        "bytes": 40817,
        "sha256": "7b13109e03f34d38c28d301b56661fe72595a65c8c4930c8efcf109afaf08c60",
        "pixel_dimensions": [
            910,
            1287
        ],
        "rendered_from_pdf_sha256": "4c12ba79862a192c7058a3d2c57da99d51e2f9490d233643938ecfb9bbe57e31",
        "render_method": "pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing"
    },
    "LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM": {
        "page": 1,
        "path": "domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_verification_request.page1.png",
        "bytes": 74744,
        "sha256": "921fd38080033d13d7fdc19ccc20a140e0eb537056cfeccabbfc8dfe73760b15",
        "pixel_dimensions": [
            910,
            1287
        ],
        "rendered_from_pdf_sha256": "c361bb950ad448dfa88f840e0edc90edd181877360f31442144554d1f14c3e0a",
        "render_method": "pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing"
    }
}
PDF_PASSAGE_DIGESTS = {
    "LB-SRC-DGCS-IDENTIFICATION-FORM": "cf8541cbe5b4242a444fd5790a8bc732e45f35930de8151ee2e43f14271cdf9a",
    "LB-SRC-DGCS-COLLECTION-FORM": "9965984d9caa307c650ca1dbc5f2673302312b550867ed094272b1df09498da9",
    "LB-SRC-DGCS-FINGERPRINT-INABILITY-FORM": "360a13a426d58d57b3641c782d6ba607c8de23947cf69f974d2c095477512a7a",
    "LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM": "38c6ffeecdfc66642f3cf43f3c34a0c7dce213d9115454dabd3eb3e3bca39810"
}
DOCUMENT_BINDINGS = {
    "LB-SRC-DGCS-ID-MECHANISM": {
        "url": "https://www.dgcs.gov.lb/arabic/application-mechanisms/mechanism5",
        "captured_at_utc": "2026-10-25T21:35:57.605802+00:00",
        "media_type": "text/html",
        "authority": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية",
        "language": "ar"
    },
    "LB-SRC-DGCS-IDENTITY": {
        "url": "https://www.dgcs.gov.lb/arabic/identitycard",
        "captured_at_utc": "2026-10-25T21:35:43.150352+00:00",
        "media_type": "text/html",
        "authority": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية",
        "language": "ar"
    },
    "LB-SRC-DGCS-IDENTIFICATION-FORM": {
        "url": "https://www.dgcs.gov.lb/ContentFiles/133File4.PDF?v=202610252135",
        "captured_at_utc": "2026-10-28T16:24:56.082476+00:00",
        "media_type": "application/pdf",
        "authority": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية",
        "language": "ar"
    },
    "LB-SRC-DGCS-COLLECTION-FORM": {
        "url": "https://www.dgcs.gov.lb/ContentFiles/112File4.pdf?v=202610252135",
        "captured_at_utc": "2026-10-28T16:24:56.083651+00:00",
        "media_type": "application/pdf",
        "authority": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية",
        "language": "ar"
    },
    "LB-SRC-DGCS-FINGERPRINT-INABILITY-FORM": {
        "url": "https://www.dgcs.gov.lb/ContentFiles/161File4.pdf?v=202610252135",
        "captured_at_utc": "2026-10-28T16:24:56.084094+00:00",
        "media_type": "application/pdf",
        "authority": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية",
        "language": "ar"
    },
    "LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM": {
        "url": "https://www.dgcs.gov.lb/ContentFiles/162File4.pdf?v=202610252135",
        "captured_at_utc": "2026-10-28T16:24:56.084490+00:00",
        "media_type": "application/pdf",
        "authority": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية",
        "language": "ar"
    }
}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


class EvidenceError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise EvidenceError(message)


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attributes, self.parent = tag, dict(attrs), parent
        self.children = []

    def text(self):
        parts = [child if isinstance(child, str) else child.text() for child in self.children]
        return re.sub(r"\s+", " ", " ".join(parts)).strip()

    def nodes(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.nodes()


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {})
        self.current = self.root
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        node = self.current
        while node.parent:
            if node.tag == tag:
                self.current = node.parent
                return
            node = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def one(nodes, label):
    nodes = list(nodes)
    require(len(nodes) == 1, f"Expected one {label}, found {len(nodes)}")
    return nodes[0]


def has_class(node, value):
    return value in node.attributes.get("class", "").split()


def after_heading(body, text):
    children = [node for node in body.children if isinstance(node, Node)]
    heading = one((n for n in children if n.tag == "h6" and n.text() == text), text)
    index = children.index(heading)
    require(index + 1 < len(children) and children[index + 1].tag == "ul",
            "Heading no longer directly precedes its complete list")
    return children[index + 1]


def html_projection(raw, source_id, files):
    """Derive fixed complete sections, never accept arbitrary narrowed selectors."""
    document = Document(raw.decode("utf-8", errors="strict"))
    nodes = list(document.root.nodes())
    title = one((n for n in nodes if n.tag == "title"), "page title").text()
    if source_id == "LB-SRC-DGCS-ID-MECHANISM":
        label = one((n for n in nodes if n.tag == "div" and has_class(n, "toggleTitle")
                     and n.text() == "بطاقة هوية"), "identity service toggle")
        toggle = label.parent
        content = one((n for n in toggle.children if isinstance(n, Node)
                       and n.tag == "div" and has_class(n, "toggleContent")), "identity toggle content")
        body = one((n for n in content.children if isinstance(n, Node) and n.tag == "div"
                    and has_class(n, "body1") and any(isinstance(c, Node) and c.tag == "h6"
                                                    for c in n.children)), "identity service body")
        body_anchor = "div.toggleItem > div.toggleTitle[بطاقة هوية] + div.toggleContent > div.body1[h6]"
    elif source_id == "LB-SRC-DGCS-IDENTITY":
        label = one((n for n in nodes if n.tag == "h5" and n.text() == "الإستحصال على بطاقة هوية"),
                    "identity service heading")
        body = label.parent
        body_anchor = "div.body1 > h5[الإستحصال على بطاقة هوية]"
    else:
        raise EvidenceError("Unexpected HTML source")
    passages = []
    for number, heading in ((1, "المستندات المرفقة وأماكن إنجازها"), (2, "ملاحظات")):
        section = after_heading(body, heading)
        passages.append({"passage_id": f"P{number}", "heading": heading, "text": section.text(),
                         "extraction_method": "exact_HTML_DOM_text_whitespace_normalized",
                         "locator": {"body_anchor": body_anchor, "heading": heading,
                                     "selection": "complete_immediately_following_ul"}})
    table = one((n for n in body.nodes() if n.tag == "table"), "workflow table")
    head = one((n for n in table.children if isinstance(n, Node) and n.tag == "thead"), "table head")
    body_rows = one((n for n in table.children if isinstance(n, Node) and n.tag == "tbody"), "table body")
    headers = [n.text() for n in head.nodes() if n.tag in {"th", "td"}]
    rows = [[n.text() for n in row.children if isinstance(n, Node) and n.tag in {"th", "td"}]
            for row in body_rows.children if isinstance(row, Node) and row.tag == "tr"]
    require(headers == ["آلية سير المعاملة", "مدة إنجازه", "الرسم المتوجب"] and len(rows) == 1
            and len(rows[0]) == 3 and rows[0][1] == "", "Workflow columns or empty duration differ")
    passages.append({"passage_id": "P3", "heading": headers[0], "text": table.text(),
                     "extraction_method": "exact_HTML_DOM_text_and_column_cells",
                     "table": {"columns": headers, "rows": rows},
                     "locator": {"body_anchor": body_anchor, "selection": "complete_descendant_table"}})
    forms_heading = one((n for n in nodes if n.tag == "h2" and n.text() == "نماذج واستمارات"),
                        "forms heading")
    forms = forms_heading.parent
    links = []
    by_url = {item["url"]: item for item in files}
    for anchor in (n for n in forms.nodes() if n.tag == "a"):
        caption = one((n for n in anchor.nodes() if n.tag == "div" and has_class(n, "Title")),
                      "file-link caption").text()
        href = anchor.attributes["href"]
        require(href in by_url, "Linked official form is absent from the retained file catalogue")
        file = by_url[href]
        require(caption == file["title"], "File catalogue title differs from its actual source caption")
        links.append({"label": caption, "url": href, "file_id": file["file_id"], "source_id": file["source_id"]})
    require(len(links) == 4 and len({link["url"] for link in links}) == 4,
            "Complete four-form source list must be preserved")
    passages.append({"passage_id": "P4", "heading": forms_heading.text(), "text": forms.text(),
                     "source_links": links, "extraction_method": "exact_HTML_DOM_text_and_actual_anchors",
                     "locator": {"selection": "parent_container_of_unique_h2", "heading": forms_heading.text()}})
    if source_id == "LB-SRC-DGCS-ID-MECHANISM":
        heading = "كيفية الحصول على تقرير بصمات (في حالة البصمات غير الصالحة)"
        label = one((n for n in nodes if n.tag == "div" and has_class(n, "toggleTitle") and n.text() == heading),
                    "separate fingerprint service")
        content = one((n for n in label.parent.children if isinstance(n, Node)
                       and n.tag == "div" and has_class(n, "toggleContent")), "fingerprint content")
        links = [{"label": n.text(), "url": n.attributes["href"]}
                 for n in content.nodes() if n.tag == "a"]
        require(links == [{"label": "إفادة تعذر من المختار", "url": "/ContentFiles/150FilePath14.pdf"},
                          {"label": "طلب للكشف على البصمات", "url": "/ContentFiles/150FilePath24.pdf"}],
                "Fingerprint-service links differ from original anchors")
        passages.append({"passage_id": "P5", "heading": heading, "text": content.text(),
                         "source_links": links, "extraction_method": "exact_HTML_DOM_text_and_actual_anchors",
                         "locator": {"selection": "complete_toggleContent", "toggle_heading": heading}})
    return title, passages


def _path(relative, root):
    require(isinstance(relative, str) and not Path(relative).is_absolute() and ".." not in Path(relative).parts,
            "Evidence path must remain repository-relative")
    path = (Path(root) / relative).resolve()
    require(path.is_relative_to(Path(root).resolve()), "Evidence path escapes repository")
    return path


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def verify(map_path=None, *, root=ROOT, source_map=None):
    data = (json.loads((PACKAGE / "sources.json" if map_path is None else Path(map_path)).read_text(encoding="utf-8"))
            if source_map is None else source_map)
    documents, files = data["documents"], data["files"]
    require([source["source_id"] for source in documents] == list(CAPTURES), "Retained document collection differs")
    expected_file_ids = ["LB-FILE-DGCS-IDENTIFICATION", "LB-FILE-DGCS-COLLECTION",
                         "LB-FILE-DGCS-FINGERPRINT-INABILITY", "LB-FILE-DGCS-FINGERPRINT-VERIFICATION"]
    require([file["file_id"] for file in files] == expected_file_ids, "Retained four-file catalogue differs")
    require([file["source_id"] for file in files] == [sid for sid in CAPTURES if sid.endswith("-FORM")],
            "File identifiers must remain bound to their original PDF source identities")
    html_count = pdf_count = html_passages = pdf_passages = 0
    for source in documents:
        source_id, evidence = source["source_id"], source["evidence"]
        require(all(source.get(key) == value for key, value in DOCUMENT_BINDINGS[source_id].items()),
                "Source authority, URL, capture date, language or media binding changed")
        pinned = CAPTURES[source_id]
        require(evidence == pinned, "Capture identity or metadata differs from the frozen bytes")
        raw = _path(evidence["path"], root).read_bytes()
        require(len(raw) == evidence["bytes"] and hashlib.sha256(raw).hexdigest() == evidence["sha256"],
                "Retained source bytes differ: " + source_id)
        require(source["effective_date"] is None, "No legal effective date has been established")
        if source["media_type"] == "text/html":
            title, passages = html_projection(raw, source_id, files)
            require(source["title"] == title and source["passages"] == passages,
                    "HTML source title, complete quotation, column or link differs: " + source_id)
            html_count += 1
            html_passages += len(passages)
        else:
            require(source["media_type"] == "application/pdf" and raw.startswith(b"%PDF-"), "Expected an actual PDF capture")
            image = source["page_images"][0]
            require(source["page_images"] == [PDF_IMAGES[source_id]], "Frozen PDF page-image metadata changed")
            image_bytes = _path(image["path"], root).read_bytes()
            require(image_bytes.startswith(b"\x89PNG\r\n\x1a\n") and hashlib.sha256(image_bytes).hexdigest() == image["sha256"]
                    and len(image_bytes) == image["bytes"], "Retained PDF rendering changed")
            require([int.from_bytes(image_bytes[16:20], "big"), int.from_bytes(image_bytes[20:24], "big")]
                    == image["pixel_dimensions"], "Page image dimensions differ")
            require(image["rendered_from_pdf_sha256"] == evidence["sha256"], "Page render is not bound to this PDF")
            require(hashlib.sha256(_canonical(source["passages"])).hexdigest() == PDF_PASSAGE_DIGESTS[source_id],
                    "Frozen visual transcription differs; this check does not establish transcription accuracy")
            for passage in source["passages"]:
                require(passage["page"] == 1 and passage["extraction_method"] == "AI_visual_transcription"
                        and passage["human_review"] == "pending", "PDF passage review/method provenance changed")
                box = passage["region"]["bbox"]
                require(passage["region"]["coordinate_space"] == "normalized_top_left"
                        and len(box) == 4 and all(type(v) in (int, float) and 0 <= v <= 1 for v in box)
                        and box[0] < box[2] and box[1] < box[3], "Invalid page-region bounds")
                require(passage["page_image_sha256"] == image["sha256"], "Passage is not bound to the retained page image")
            pdf_count += 1
            pdf_passages += len(source["passages"])
    by_source = {source["source_id"]: source for source in documents}
    for file in files:
        source = by_source[file["source_id"]]
        require(source["file_id"] == file["file_id"] and file["media_type"] == source["media_type"] == "application/pdf"
                and file["title"] == source["title"] and file["captured_at_utc"] == source["captured_at_utc"]
                and file["url"] == source["url"] and file["bytes"] == source["evidence"]["bytes"]
                and file["sha256"] == source["evidence"]["sha256"], "File catalogue differs from retained PDF")
    return {"documents_verified": len(documents), "html_documents_verified": html_count,
            "pdf_documents_verified": pdf_count, "html_passages_structurally_verified": html_passages,
            "pdf_passages_frozen_not_semantically_verified": pdf_passages, "official_files_verified": len(files),
            "empty_duration_cells_verified": html_count, "html_form_links_verified": html_count * len(files),
            "pdf_transcription_accuracy": "pending_human_review_not_proved_by_hashes",
            "network_requests": 0, "model_calls": 0, "independent_human_review": False}


if __name__ == "__main__":
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
