"""Tool-language controls change presentation, never task facts or permissions."""
from copy import deepcopy
import hashlib
import json
import unittest
from unittest.mock import patch

from domains.government.scenarios.lb_civil_extract_inquiry import conditions
from runtime.runner import load_trial
from runtime.types import ConstructionError


class GovernmentConditionTests(unittest.TestCase):
    def test_both_tasks_have_identical_question_policy_scoring_and_limits(self):
        arabic = conditions.load_condition_trial("ar")
        english = conditions.load_condition_trial("en")
        self.assertEqual(arabic.state, english.state)
        self.assertEqual(arabic.policy, english.policy)
        left, right = deepcopy(arabic.task), deepcopy(english.task)
        for task in (left, right):
            task["language"].pop("tool_descriptions")
            task["language"].pop("tool_error_messages")
            task["environment"].pop("tools_ref")
        self.assertEqual(left, right)
        self.assertEqual(arabic.tools, {t["name"]: t for t in conditions.tools_for_condition("ar")})
        self.assertEqual(english.tools, {t["name"]: t for t in conditions.tools_for_condition("en")})

    def test_catalogs_have_the_same_executable_structure_and_description_coverage(self):
        arabic = conditions.tools_for_condition("ar")
        english = conditions.tools_for_condition("en")
        self.assertEqual(conditions._structure(arabic), conditions._structure(english))
        self.assertEqual(set(conditions._descriptions(arabic)), set(conditions._descriptions(english)))
        self.assertNotEqual(arabic, english)
        self.assertEqual(conditions.condition_metadata("ar")["interface_id"],
                         conditions.condition_metadata("en")["interface_id"])
        for language in ("ar", "en"):
            metadata = conditions.condition_metadata(language)
            raw = (conditions.ROOT / conditions.EXPECTED_REFS[language]).read_bytes()
            self.assertEqual(metadata["tools_sha256"], hashlib.sha256(raw).hexdigest())

    def test_successful_observations_are_identical_and_runs_are_isolated(self):
        trials = [conditions.load_condition_trial(language) for language in ("ar", "en")]
        listings = [trial.call("list_documents") for trial in trials]
        self.assertEqual(*listings)
        search = [trial.call("search_documents", query="وفاة", limit=2) for trial in trials]
        self.assertEqual(*search)
        self.assertGreater(search[0]["total_matches"], 0)
        for source in listings[0]["documents"]:
            for page in range(1, source["page_count"] + 1):
                observed = [trial.call("read_document", document_id=source["document_id"],
                                       page=page, max_lines=120) for trial in trials]
                self.assertEqual(*observed)
        trials[0].state["test_only_isolation_marker"] = True
        self.assertNotIn("test_only_isolation_marker", trials[1].state)

    def test_all_argument_error_paths_are_localized_before_the_public_observation(self):
        invalid = [None, {}, {"document_id": 7}, {"document_id": ""},
                   {"document_id": "x" * 101}, {"document_id": "x", "extra": True}]
        for language in ("ar", "en"):
            trial = conditions.load_condition_trial(language)
            for arguments in invalid:
                with self.subTest(language=language, arguments=arguments):
                    observed = trial.step({"type": "tool_call", "name": "read_document", "arguments": arguments})
                    self.assertEqual(observed["error"]["code"], "INVALID_ARGUMENTS")
                    self.assertEqual(observed["error"]["message"], conditions.error_messages_for(language)["INVALID_ARGUMENTS"])
                    last = trial.public_view()["messages"][-1]
                    self.assertEqual(last["result"], observed)
            self.assertEqual(trial.state, trial.initial_state)
            diagnostics = [entry for entry in trial.trace if entry["kind"] == "tool_error_diagnostic"]
            self.assertEqual(len(diagnostics), len(invalid))
            self.assertTrue(all(entry["visibility"] == "private" for entry in diagnostics))
            self.assertNotIn("native_message", json.dumps(trial.public_view()))

    def test_search_errors_missing_ranges_and_unknown_tools_use_the_condition_language(self):
        cases = [("search_documents", {"query": "---"}, "INVALID_ARGUMENTS"),
                 ("read_document", {"document_id": "DGCS-ELECTRONIC-20261025", "page": 999}, "NOT_FOUND"),
                 ("search_documents", {"query": "نص", "document_id": "missing"}, "NOT_FOUND"),
                 ("read_source_document", {}, "UNKNOWN_TOOL")]
        for language in ("ar", "en"):
            trial = conditions.load_condition_trial(language)
            for name, arguments, code in cases:
                with self.subTest(language=language, name=name):
                    observed = trial.step({"type": "tool_call", "name": name, "arguments": arguments})
                    self.assertEqual(observed["error"]["code"], code)
                    self.assertEqual(observed["error"]["message"], conditions.error_messages_for(language)[code])
            self.assertEqual(trial.state, trial.initial_state)

    def test_executable_schema_drift_cannot_be_disguised_as_translation(self):
        original = conditions._read

        def altered(path):
            value = original(path)
            if path.name == "tools.ar.json":
                next(t for t in value if t["name"] == "read_document")["parameters"]["properties"]["document_id"]["maxLength"] = 101
            return value

        with patch.object(conditions, "_read", side_effect=altered):
            with self.assertRaisesRegex(ConstructionError, "differ only"):
                conditions.load_condition_trial("ar")

    def test_missing_translation_or_inconsistent_error_documentation_is_rejected(self):
        original = conditions._read
        for change in ("description", "error"):
            def altered(path):
                value = original(path)
                if path.name == "tools.ar.json":
                    if change == "description":
                        del next(t for t in value if t["name"] == "read_document")["parameters"]["properties"]["document_id"]["description"]
                    else:
                        value[0]["errors"][0]["description"] = "deliberately mismatched test translation"
                return value
            with self.subTest(change=change), patch.object(conditions, "_read", side_effect=altered):
                with self.assertRaises(ConstructionError):
                    conditions.load_condition_trial("ar")

    def test_invalid_language_or_independent_override_is_rejected(self):
        for value in (None, "", "fr", "AR"):
            with self.subTest(value=value), self.assertRaises(ConstructionError):
                conditions.load_condition_trial(value)
        for kwargs in ({"task_override": {}}, {"tool_error_messages": {}}):
            with self.assertRaises(ConstructionError):
                conditions.load_condition_trial("ar", **kwargs)

    def test_task_identity_is_unversioned_and_revision_selectors_are_rejected(self):
        task = conditions.task_for_condition("ar")
        metadata = conditions.condition_metadata("ar")
        self.assertNotIn("context", task["agent_input"])
        self.assertNotIn("task_version", task)
        self.assertNotIn("task_version", metadata)
        self.assertNotIn("version", metadata)
        self.assertEqual(metadata["interface_id"], "gov-complete-document-tools")
        for field in ("version", "task_version"):
            with self.subTest(field=field), self.assertRaisesRegex(ConstructionError, "unversioned"):
                conditions.task_for_condition("ar", {**task, field: "obsolete"})

    def test_condition_identity_and_absence_of_revision_selectors_are_enforced(self):
        original = conditions._read
        for field, value in (("interface_id", "different-interface"),
                             ("task_version", "obsolete"), ("version", "obsolete")):
            def altered(path):
                result = original(path)
                if path == conditions.CONDITIONS_PATH:
                    result[field] = value
                return result
            with self.subTest(field=field), patch.object(conditions, "_read", side_effect=altered):
                with self.assertRaises(ConstructionError):
                    conditions.load_condition_trial("ar")

    def test_error_presentation_mapping_is_validated_and_default_runtime_is_unchanged(self):
        for invalid in ([], {"": "text"}, {"NOT_FOUND": ""}, {"NOT_FOUND": 12}):
            with self.subTest(mapping=invalid), self.assertRaises(ConstructionError):
                load_trial(conditions.TASK_ID, tool_error_messages=invalid)
        trial = load_trial(conditions.TASK_ID)
        result = trial.call("read_document", document_id="missing")
        self.assertEqual(result["error"]["message"], "No retained document, page or line range has that address.")
        self.assertEqual(trial.tool_error_messages, {})


if __name__ == "__main__":
    unittest.main()
