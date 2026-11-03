#!/usr/bin/env python3
"""Verify retained UAE source bytes and category-preserving DOM quotations.

This performs no network requests, legal interpretation or model calls. Missing,
changed or structurally mismatched evidence is an error; text is never replaced.
"""
from __future__ import annotations

import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr"}


class EvidenceError(ValueError):
    pass


class Node:
    def __init__(self, tag, attributes, parent=None):
        self.tag, self.attributes, self.parent = tag, dict(attributes), parent
        self.children = []

    def text(self):
        """DOM text with entity decoding and whitespace normalization only."""
        parts = [child if isinstance(child, str) else child.text() for child in self.children]
        return re.sub(r"\s+", " ", " ".join(parts)).strip()


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {})
        self.current, self.nodes = self.root, []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        self.nodes.append(node)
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

    def select(self, selector):
        allowed = {"tag", "classes", "attributes", "text", "ascend"}
        if not isinstance(selector, dict) or set(selector) - allowed:
            raise EvidenceError("Unsupported selector")
        if (not isinstance(selector.get("tag"), str) or
                type(selector.get("ascend", 0)) is not int or selector.get("ascend", 0) < 0):
            raise EvidenceError("Invalid structural selector")
        matches = []
        for node in self.nodes:
            if node.tag != selector["tag"]:
                continue
            if not set(selector.get("classes", [])).issubset(node.attributes.get("class", "").split()):
                continue
            if any(node.attributes.get(k) != v for k, v in selector.get("attributes", {}).items()):
                continue
            if "text" in selector and node.text() != selector["text"]:
                continue
            for _ in range(selector.get("ascend", 0)):
                if node.parent is None:
                    raise EvidenceError("Selector climbs outside the document")
                node = node.parent
            matches.append(node)
        if len(matches) != 1:
            raise EvidenceError(f"Expected one structural node, found {len(matches)} for {selector}")
        return matches[0]


def _path(relative, root=ROOT):
    if not isinstance(relative, str) or Path(relative).is_absolute() or ".." in Path(relative).parts:
        raise EvidenceError("Evidence path must remain repository-relative")
    path = (Path(root) / relative).resolve()
    if not path.is_relative_to(Path(root).resolve()):
        raise EvidenceError("Evidence path escapes repository")
    return path


def verify(map_path=None, *, root=ROOT, source_map=None):
    map_path = PACKAGE / "sources.json" if map_path is None else Path(map_path)
    # A caller may verify the exact already-loaded object it will expose, without
    # a second map read that could authenticate a different file revision.
    data = json.loads(map_path.read_text(encoding="utf-8")) if source_map is None else source_map
    documents = data.get("documents")
    if not isinstance(documents, list) or not documents:
        raise EvidenceError("Source map must contain retained documents")
    ids, passages, category_bindings = set(), 0, 0
    for source in documents:
        if source["source_id"] in ids:
            raise EvidenceError("Duplicate source identifier")
        ids.add(source["source_id"])
        evidence = source["evidence"]
        raw = _path(evidence["path"], root).read_bytes()
        if len(raw) != evidence["bytes"] or hashlib.sha256(raw).hexdigest() != evidence["sha256"]:
            raise EvidenceError(f"Retained evidence changed: {source['source_id']}")
        document = Document(raw.decode("utf-8", errors="strict"))
        catalogs = [node for node in document.nodes if node.tag == "select"
                    and node.attributes.get("id") == "customerclassifications"]
        if len(catalogs) > 1:
            raise EvidenceError("Applicant-category selector is ambiguous")
        category_options = ([node for node in catalogs[0].children
                             if isinstance(node, Node) and node.tag == "option"] if catalogs else [])
        option_values = [node.attributes.get("value") for node in category_options]
        if any(not isinstance(value, str) or not value for value in option_values) or len(set(option_values)) != len(option_values):
            raise EvidenceError("Applicant-category options are malformed")
        title = document.select(source["title_locator"]).text()
        if title != source["title"]:
            raise EvidenceError("Source title differs from actual retained DOM")
        seen = set()
        for passage in source["passages"]:
            if passage["passage_id"] in seen:
                raise EvidenceError("Duplicate passage identifier")
            seen.add(passage["passage_id"])
            node = document.select(passage["locator"])
            if node.text() != passage["text"]:
                raise EvidenceError(f"Quotation differs from structural node: {source['source_id']}#{passage['passage_id']}")
            if document.select(passage["heading_locator"]).text() != passage["heading"]:
                raise EvidenceError("Passage heading differs from retained source heading")
            # Derive scope from the actual source selector and node classes,
            # never from editable map labels. Emptying a scoped category or
            # relabelling it as shared text must not erase its applicability.
            expected_categories = [value for value in option_values
                                   if value in node.attributes.get("class", "").split()]
            expected_binding = ("node_class" if expected_categories else
                                "source_wide" if catalogs else "in_text")
            if passage["category"] != expected_categories or passage["category_binding"] != expected_binding:
                raise EvidenceError("Passage category scope differs from its actual DOM category classes")
            if passage["category"] != [item["value"] for item in passage["category_evidence"]]:
                raise EvidenceError("Public category labels differ from their structural evidence")
            for category in passage["category_evidence"]:
                option = document.select(category["locator"])
                if (option.attributes.get("value") != category["value"] or
                        option.text() != category["label"]):
                    raise EvidenceError("Category label does not match its actual source option")
                if passage["category_binding"] == "node_class" and category["value"] not in node.attributes.get("class", "").split():
                    raise EvidenceError("Category option is not attached to this source section")
                category_bindings += 1
            if passage["category_binding"] not in {"node_class", "source_wide", "in_text"}:
                raise EvidenceError("Unknown category binding")
            if "related_service_link" in passage:
                related = passage["related_service_link"]
                heading = document.select({"tag": "h3", "attributes": {"id": related["service_id"]}})
                links = [child.attributes.get("href") for child in heading.children
                         if isinstance(child, Node) and child.tag == "a"]
                if links != [related["url"]]:
                    raise EvidenceError("Related-service link differs from actual retained anchor")
            passages += 1
        # A comparison task must not flatten distinct applicant sections. Exact
        # section quotation + option binding is checked above, not a keyword guess.
    return {"documents_verified": len(documents), "passages_verified": passages,
            "category_bindings_verified": category_bindings,
            "network_requests": 0, "model_calls": 0, "independent_human_review": False}


if __name__ == "__main__":
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
