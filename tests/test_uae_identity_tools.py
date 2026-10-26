"""Preservation, isolation and matched-language contracts for the UAE sources."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from domains.government.scenarios.ae_identity_service_routing import conditions, tools, verify_sources
from runtime.schema import validate
from runtime.types import ConstructionError, ToolError


class UAEIdentitySourceTests(unittest.TestCase):
    def test_original_capture_and_catalog_bytes_are_preserved(self):
        specification = tools.ROOT / "docs/government/uae_identity_routing"
        for filename, _, _, _ in tools.SOURCE_CAPTURES.values():
            self.assertEqual((specification / "evidence" / filename).read_bytes(),
                             (tools.PACKAGE / "evidence" / filename).read_bytes())
        for filename in ("tools.json", "tools.ar.json"):
            self.assertEqual((specification / filename).read_bytes(),
                             (tools.PACKAGE / filename).read_bytes())
        self.assertEqual(verify_sources.verify(), {
            "documents_verified": 3, "passages_verified": 20,
            "category_bindings_verified": 8, "network_requests": 0,
            "model_calls": 0, "independent_human_review": False})

    def test_all_source_wording_and_locators_match_frozen_specification(self):
        original = json.loads((tools.ROOT / "docs/government/uae_identity_routing/source_map.json").read_text())
        actual = tools.trusted_sources()
        for before, after in zip(original["documents"], actual["documents"]):
            before["evidence"]["path"] = after["evidence"]["path"]
            self.assertEqual(before, after)

    def test_source_categories_keep_actual_codes_labels_and_scope(self):
        docs = {d["source_id"]: tools.public_document(d) for d in tools.trusted_sources()["documents"]}
        replacement = docs["AE-SRC-ICP-ID-REPLACEMENT"]["passages"]
        renewal = docs["AE-SRC-ICP-ID-RENEWAL"]["passages"]
        self.assertEqual(replacement[1]["category"], ["UAECitizen", "Resident", "GCCcitizens"])
        self.assertEqual([p["category"] for p in renewal[1:4]],
                         [["Resident"], ["UAECitizen"], ["GCCCitizen"]])
        for document in docs.values():
            for passage in document["passages"]:
                self.assertEqual(passage["category"], [c["value"] for c in passage["category_evidence"]])
                for category in passage["category_evidence"]:
                    self.assertEqual(set(category), {"value", "label"})
                    self.assertTrue(category["label"].strip())
        self.assertEqual(renewal[5]["category"], [])
        # The renewal page itself retains the genuine related replacement card.
        self.assertIn("بنفس مدة صلاحية البطاقة الأصلية", renewal[7]["text"])

    def test_public_projection_ignores_untrusted_whitelist_and_private_fields(self):
        sources = tools.trusted_sources()
        document = sources["documents"][1]
        document["private_construction_notes"] = {"answer": "private sentinel"}
        document["passages"][1]["private_answer"] = "private sentinel"
        document["passages"][1]["category_evidence"][0]["secret"] = "private sentinel"
        sources["public_projection"]["document_fields"].append("private_construction_notes")
        projected = tools.public_document(document)
        self.assertEqual(set(projected), set(tools.METADATA_FIELDS) | {"passages"})
        for passage in projected["passages"]:
            self.assertEqual(set(passage), {"passage_id", "heading", "category", "category_evidence", "text"})
        serialized = json.dumps(projected, ensure_ascii=False)
        for private in ("private sentinel", "evidence/", "locator", "category_binding",
                        "related_service_link", "private_construction_notes", "original_archive_path"):
            self.assertNotIn(private, serialized)

    def test_changed_raw_bytes_are_not_returned_or_synthesized(self):
        filename = tools.SOURCE_CAPTURES["AE-SRC-UAE-IDENTITY"][0]
        capture = tools.PACKAGE / "evidence" / filename
        original = Path.read_bytes
        def altered(path):
            return b"corrupt retained evidence" if path == capture else original(path)
        with patch.object(Path, "read_bytes", altered):
            with self.assertRaisesRegex(verify_sources.EvidenceError, "Retained evidence changed"):
                tools.execute(tools.trusted_database(), "read_source_document", {"source_id": "AE-SRC-UAE-IDENTITY"})

    def test_missing_raw_capture_cannot_be_replaced(self):
        capture = tools.PACKAGE / "evidence" / tools.SOURCE_CAPTURES["AE-SRC-UAE-IDENTITY"][0]
        original = Path.read_bytes
        def missing(path):
            if path == capture:
                raise FileNotFoundError(path)
            return original(path)
        with patch.object(Path, "read_bytes", missing), self.assertRaises(FileNotFoundError):
            tools.trusted_sources()

    def test_changed_quotations_and_erased_or_false_category_scope_fail(self):
        original = tools._read
        def changed(kind):
            def read(path):
                value = original(path)
                if path == tools.SOURCES_PATH:
                    passage = value["documents"][2]["passages"][1]
                    if kind == "quote":
                        passage["text"] += " fabricated clause"
                    elif kind == "erase":
                        passage["category"] = []
                        passage["category_evidence"] = []
                    elif kind == "relabel":
                        passage["category_binding"] = "source_wide"
                    elif kind == "wrong_category":
                        passage["category"] = ["UAECitizen"]
                        passage["category_evidence"] = deepcopy(value["documents"][2]["passages"][2]["category_evidence"])
                    elif kind == "common_category_erasure":
                        common = value["documents"][1]["passages"][1]
                        common["category"].pop()
                        common["category_evidence"].pop()
                return value
            return read
        for kind in ("quote", "erase", "relabel", "wrong_category", "common_category_erasure"):
            with self.subTest(kind=kind), patch.object(tools, "_read", side_effect=changed(kind)):
                with self.assertRaises(verify_sources.EvidenceError):
                    tools.trusted_sources()

    def test_missing_passages_or_rewritten_raw_manifest_fail(self):
        original = tools._read
        for kind in ("missing_passage", "missing_document", "digest", "path"):
            def altered(path):
                value = original(path)
                if path == tools.SOURCES_PATH:
                    if kind == "missing_passage":
                        value["documents"][2]["passages"].pop(2)
                    elif kind == "missing_document":
                        value["documents"].pop()
                    elif kind == "digest":
                        value["documents"][0]["evidence"]["sha256"] = "0" * 64
                    else:
                        value["documents"][0]["evidence"]["path"] = "docs/government/uae_identity_routing/evidence/uae_emirates_id_20261025.html"
                return value
            with self.subTest(kind=kind), patch.object(tools, "_read", side_effect=altered):
                with self.assertRaises(RuntimeError):
                    tools.trusted_sources()


class UAEIdentityReadOnlyToolTests(unittest.TestCase):
    def test_two_source_path_is_available_without_forced_third_read(self):
        state = tools.trusted_database()
        before = deepcopy(state)
        listing = tools.execute(state, "list_source_documents", {})
        self.assertEqual([d["source_id"] for d in listing.data["documents"]], state["source_ids"])
        self.assertTrue(all("passages" not in d for d in listing.data["documents"]))
        for source_id in ("AE-SRC-UAE-IDENTITY", "AE-SRC-ICP-ID-RENEWAL"):
            result = tools.execute(state, "read_source_document", {"source_id": source_id})
            self.assertEqual(result.data["source_id"], source_id)
            self.assertFalse(result.committed)
        self.assertEqual(state, before)

    def test_returned_values_and_resets_are_independent(self):
        state = tools.trusted_database()
        first = tools.execute(state, "read_source_document", {"source_id": "AE-SRC-ICP-ID-RENEWAL"}).data
        before = deepcopy(first)
        first["passages"][1]["category"].clear()
        first["passages"][1]["category_evidence"][0]["label"] = "external edit"
        self.assertEqual(tools.execute(state, "read_source_document", {"source_id": "AE-SRC-ICP-ID-RENEWAL"}).data, before)
        state["source_ids"].clear()
        self.assertEqual(tools.trusted_database()["source_ids"], list(tools.SOURCE_CAPTURES))

    def test_bad_arguments_and_unknown_tools_reject_before_source_access(self):
        cases = [("read_source_document", {}), ("read_source_document", {"source_id": 1}),
                 ("read_source_document", {"source_id": ""}), ("read_source_document", {"source_id": "x" * 101}),
                 ("read_source_document", {"source_id": "x", "path": "/tmp/file"}),
                 ("list_source_documents", {"extra": 1}), ("list_source_documents", []),
                 ("read_source_document", None)]
        state = tools.trusted_database()
        for name, arguments in cases:
            with self.subTest(name=name, arguments=arguments), patch.object(tools, "trusted_sources") as source_read:
                with self.assertRaises(ToolError) as error:
                    tools.execute(state, name, arguments)
                self.assertEqual(error.exception.code, "INVALID_ARGUMENTS")
                source_read.assert_not_called()
        for name in ("web_search", "save_guide", None, []):
            with self.subTest(name=name), self.assertRaises(ToolError) as error:
                tools.execute(state, name, {})
            self.assertEqual(error.exception.code, "UNKNOWN_TOOL")
        self.assertEqual(state, tools.trusted_database())

    def test_unknown_source_is_documented_error_without_mutation(self):
        state = tools.trusted_database()
        with self.assertRaises(ToolError) as error:
            tools.execute(state, "read_source_document", {"source_id": "missing-source"})
        self.assertEqual(error.exception.code, "NOT_FOUND")
        self.assertEqual(state, tools.trusted_database())

    def test_modified_database_fails_as_infrastructure(self):
        state = tools.trusted_database()
        state["source_ids"].pop()
        with self.assertRaisesRegex(RuntimeError, "state was changed"):
            tools.execute(state, "list_source_documents", {})
        original = tools._read
        def altered(path):
            value = original(path)
            if path == tools.DATABASE_PATH:
                value["injected_source"] = "made up"
            return value
        with patch.object(tools, "_read", side_effect=altered), self.assertRaises(RuntimeError):
            tools.trusted_database()


class UAEIdentityConditionTests(unittest.TestCase):
    def test_language_variation_is_descriptions_only_and_versions_are_fixed(self):
        ar, en = [conditions.tools_for_condition(language) for language in ("ar", "en")]
        self.assertNotEqual(ar, en)
        self.assertEqual(conditions._structure(ar), conditions._structure(en))
        self.assertEqual(set(conditions._descriptions(ar)), set(conditions._descriptions(en)))
        for language in ("ar", "en"):
            metadata = conditions.condition_metadata(language)
            self.assertEqual(metadata["version"], "uae-identity-tools-v1")
            self.assertEqual(metadata["task_version"], "1.0")
            for tool in conditions.tools_for_condition(language):
                self.assertEqual(tool["effect"], "read")
                self.assertTrue(all(e["commit_state"] == "not_committed" for e in tool["errors"]))

    def test_condition_rejects_schema_drift_or_independent_binding_override(self):
        original = conditions._read
        def altered(path):
            value = original(path)
            if path.name == "tools.ar.json":
                value[1]["parameters"]["properties"]["source_id"]["maxLength"] = 101
            return value
        with patch.object(conditions, "_read", side_effect=altered):
            with self.assertRaisesRegex(ConstructionError, "differ only"):
                conditions.tools_for_condition("ar")
        with self.assertRaises(ConstructionError):
            conditions.load_condition_trial("fr")
        with self.assertRaises(ConstructionError):
            conditions.load_condition_trial("ar", task_override={})

    def test_registered_runtime_observations_match_in_both_languages(self):
        trials = [conditions.load_condition_trial(language) for language in ("ar", "en")]
        for name, arguments in (("list_source_documents", {}),
                                ("read_source_document", {"source_id": "AE-SRC-UAE-IDENTITY"}),
                                ("read_source_document", {"source_id": "AE-SRC-ICP-ID-RENEWAL"})):
            results = [trial.call(name, **arguments) for trial in trials]
            self.assertEqual(*results)
            self.assertEqual(validate(results[0], trials[0].tools[name]["returns"]), [])
        for trial in trials:
            self.assertIsNone(trial.termination)
            self.assertEqual(trial.state, trial.initial_state)
            self.assertEqual(trial.state, tools.trusted_database())

    def test_all_ordinary_errors_are_localized_without_state_change(self):
        for language in ("ar", "en"):
            trial = conditions.load_condition_trial(language)
            cases = [("NOT_FOUND", "read_source_document", {"source_id": "missing-source"}),
                     ("INVALID_ARGUMENTS", "read_source_document", {}),
                     ("UNKNOWN_TOOL", "web_search", {})]
            for code, name, arguments in cases:
                result = trial.call(name, **arguments)
                self.assertEqual(result["error"]["code"], code)
                self.assertEqual(result["error"]["message"], conditions.error_messages_for(language)[code])
                self.assertEqual(result["error"]["commit_state"], "not_committed")
            self.assertEqual(trial.state, trial.initial_state)

    def test_corrupt_source_terminates_runtime_without_observation(self):
        original = tools._read
        def erased(path):
            value = original(path)
            if path == tools.SOURCES_PATH:
                value["documents"][2]["passages"][1]["category"] = []
                value["documents"][2]["passages"][1]["category_evidence"] = []
            return value
        trial = conditions.load_condition_trial("ar")
        with patch.object(tools, "_read", side_effect=erased):
            self.assertIsNone(trial.call("read_source_document", source_id="AE-SRC-ICP-ID-RENEWAL"))
        self.assertEqual(trial.termination, "infrastructure_error")
        self.assertEqual(trial.state, trial.initial_state)
        self.assertFalse(any(entry["kind"] == "tool_result" for entry in trial.trace))


if __name__ == "__main__":
    unittest.main()
