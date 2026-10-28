#!/usr/bin/env python3
"""Check proposed source/tool contracts; does not implement or execute Task 4.

The projection below is a construction preview. It deliberately has no tool
handler, state store, API client, grader or model-generated output. Later runtime
implementation must meet these checked contracts and get its own validation.
"""
from copy import deepcopy
import json
import shutil
from pathlib import Path
import sys
import tempfile

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[2]
sys.path.insert(0, str(ROOT))
from runtime.schema import check_schema, validate
from verify_sources import EvidenceError, verify

DOCUMENT_FIELDS = (
    "source_id", "title", "url", "authority", "language", "media_type",
    "captured_at_utc", "effective_date", "file_id",
)
PASSAGE_FIELDS = (
    "passage_id", "heading", "text", "page", "table", "source_links",
    "linked_files", "extraction_method",
)
FILE_FIELDS = ("file_id", "source_id", "title", "url", "media_type", "bytes", "sha256")
PRIVATE_FIELDS = (
    "evidence", "capture_metadata_ref", "page_images", "locator", "region",
    "page_image_sha256", "private_construction_notes", "title_provenance",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def without_descriptions(value):
    if isinstance(value, dict):
        return {key: without_descriptions(item) for key, item in value.items()
                if key != "description"}
    if isinstance(value, list):
        return [without_descriptions(item) for item in value]
    return value


def public_metadata(document):
    return {key: document.get(key) for key in DOCUMENT_FIELDS}


def public_document(document, files):
    """Preview a neutral whitelist projection; never infer source content."""
    result = public_metadata(document)
    by_url = {file["url"]: file for file in files}
    result["passages"] = []
    for passage in document["passages"]:
        table = passage.get("table")
        original_links = passage.get("source_links", [])
        method = passage["extraction_method"]
        if method == "AI_visual_transcription":
            require(passage["human_review"] == "pending", "Unexpected transcription review status")
            method = "AI_visual_transcription_selected_passages_human_review_pending"
        result["passages"].append({
            "passage_id": passage["passage_id"],
            "heading": passage["heading"],
            "text": passage["text"],
            "page": passage.get("page"),
            "table": None if table is None else {
                "headers": deepcopy(table["columns"]), "rows": deepcopy(table["rows"]),
            },
            "source_links": [{"label": link["label"], "url": link["url"]}
                             for link in original_links],
            "linked_files": [{key: by_url[link["url"]][key] for key in FILE_FIELDS}
                             for link in original_links if link["url"] in by_url],
            "extraction_method": method,
        })
    return result


def keys_recursive(value):
    if isinstance(value, dict):
        yield from value
        for item in value.values():
            yield from keys_recursive(item)
    elif isinstance(value, list):
        for item in value:
            yield from keys_recursive(item)


def reject_source_mutation(data, mutate, label):
    """Exercise real evidence validation against isolated false map metadata."""
    altered = deepcopy(data)
    mutate(altered)
    with tempfile.TemporaryDirectory(prefix="lb-identity-source-control-") as directory:
        path = Path(directory) / "source_map.json"
        path.write_text(json.dumps(altered, ensure_ascii=False), encoding="utf-8")
        try:
            verify(path)
        except EvidenceError:
            return label
    raise ValueError("Negative source control was accepted: " + label)


def main():
    source_verification = verify()
    data = json.loads((PACKAGE / "source_map.json").read_text(encoding="utf-8"))
    en = json.loads((PACKAGE / "tools.json").read_text(encoding="utf-8"))
    ar = json.loads((PACKAGE / "tools.ar.json").read_text(encoding="utf-8"))
    conditions = json.loads((PACKAGE / "conditions.json").read_text(encoding="utf-8"))
    require(without_descriptions(en) == without_descriptions(ar),
            "AR/EN contracts differ outside descriptions")
    require([tool["name"] for tool in en] == [
        "list_source_documents", "read_source_document", "import_source_file",
        "read_packet", "save_packet"], "Proposed tool inventory changed")
    schemas = {tool["name"]: tool for tool in en}
    for language, tools in (("ar", ar), ("en", en)):
        for tool in tools:
            for kind in ("parameters", "returns"):
                check_schema(tool[kind])
            require({error["code"]: error["description"] for error in tool["errors"]}
                    == conditions["conditions"][language]["error_messages"],
                    "Tool ordinary errors differ from condition record")
    projection = data["public_projection"]
    require(projection["document_fields"] == list(DOCUMENT_FIELDS) + ["passages"]
            and projection["passage_fields"] == list(PASSAGE_FIELDS)
            and projection["file_fields"] == list(FILE_FIELDS)
            and projection["private_fields"] == list(PRIVATE_FIELDS),
            "Source-map projection contract differs from checked field whitelist")
    documents = [public_document(document, data["files"]) for document in data["documents"]]
    catalogue = {"documents": [public_metadata(document) for document in data["documents"]]}
    require(not validate(catalogue, schemas["list_source_documents"]["returns"]),
            "Projected catalogue does not match proposed tool return schema")
    for original, document in zip(data["documents"], documents):
        errors = validate(document, schemas["read_source_document"]["returns"])
        require(not errors, "Projected document schema failure: " + repr(errors))
        require(not set(PRIVATE_FIELDS) & set(keys_recursive(document)),
                "Private construction metadata leaked")
        for before, after in zip(original["passages"], document["passages"]):
            require(before["text"] == after["text"], "Projection changed original source text")
            require(after["source_links"] == [
                {"label": link["label"], "url": link["url"]}
                for link in before.get("source_links", [])], "Original source href was lost or replaced")
            if before.get("table") is not None:
                require(after["table"]["rows"] == before["table"]["rows"]
                        and after["table"]["headers"] == before["table"]["columns"],
                        "Projection altered original table cells or column association")
    empty = {"revision": 0, "packet": None}
    require(not validate(empty, schemas["read_packet"]["returns"]), "Initial empty packet contract invalid")
    require(not validate({"checklist_text": "مسودة", "attachment_ids": []},
                         schemas["save_packet"]["parameters"]),
            "Contract incorrectly rejects a structurally valid incomplete draft")
    controls = []
    controls.append(reject_source_mutation(data, lambda d: d["documents"][0]["passages"][0].update(
        text="نص مصطنع لا يوجد في المصدر"), "altered_html_quotation_rejected"))
    controls.append(reject_source_mutation(data, lambda d: d["documents"][2]["passages"][1].update(
        text="نص مصطنع لا يوجد في المصدر"), "altered_frozen_pdf_transcription_rejected"))
    controls.append(reject_source_mutation(data, lambda d: d["documents"][0].update(
        effective_date="2026-10-28"), "invented_effective_date_rejected"))
    controls.append(reject_source_mutation(data, lambda d: d["files"][0].update(
        source_id="LB-SRC-DGCS-COLLECTION-FORM"), "wrong_file_source_binding_rejected"))
    with tempfile.TemporaryDirectory(prefix="lb-identity-byte-control-") as directory:
        root = Path(directory)
        destination = root / PACKAGE.relative_to(ROOT) / "evidence"
        shutil.copytree(PACKAGE / "evidence", destination)
        pdf = destination / "dgcs_identification_affidavit.pdf"
        pdf.write_bytes(pdf.read_bytes() + b"invalid appended control bytes")
        try:
            verify(root=root)
        except EvidenceError:
            controls.append("altered_original_pdf_bytes_rejected")
        else:
            raise ValueError("Altered original PDF bytes were accepted")
    leaked = deepcopy(documents[0])
    leaked["private_construction_notes"] = ["illustrative private answer hint"]
    require(bool(validate(leaked, schemas["read_source_document"]["returns"])),
            "Return schema accepts leaked private metadata")
    controls.append("public_private_field_leak_rejected")
    altered_ar = deepcopy(ar)
    altered_ar[-1]["parameters"]["properties"]["attachment_ids"]["minItems"] = 1
    require(without_descriptions(en) != without_descriptions(altered_ar),
            "Parity check missed different condition constraints")
    controls.append("bilingual_constraint_change_detected")
    print(json.dumps({
        "status": "design_source_and_contract_checks_passed",
        "source_verification": source_verification,
        "tool_contracts": len(en), "conditions": len(conditions["conditions"]),
        "projected_documents": len(documents),
        "projected_passages": sum(len(d["passages"]) for d in documents),
        "original_source_links_preserved": sum(len(p["source_links"]) for d in documents for p in d["passages"]),
        "catalogue_file_links_projected": sum(len(p["linked_files"]) for d in documents for p in d["passages"]),
        "empty_packet_contract_valid": True, "incomplete_draft_structurally_allowed": True,
        "bilingual_description_only_structural_parity": True,
        "executed_negative_controls": controls,
        "not_established": ["runtime tool behavior", "packet file creation", "model task success",
                            "independent human source or language review", "current legal applicability"],
        "network_requests": 0, "model_calls": 0,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
