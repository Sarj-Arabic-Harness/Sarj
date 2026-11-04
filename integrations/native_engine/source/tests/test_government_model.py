"""Mocked API-boundary tests; no credentials or hosted model calls are needed."""
from copy import deepcopy
from contextlib import redirect_stderr
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from evaluation.evaluate import digest_record
from domains.government.scenarios.lb_civil_extract_inquiry.conditions import (
    condition_metadata, error_messages_for, load_condition_trial, tools_for_condition,
)
from scripts import run_government_model as runner


def response(*items, usage=True, **overrides):
    value = {"id": "response-test", "model": "mock-returned-model", "status": "completed",
             "output": list(items)}
    if usage:
        value["usage"] = {"input_tokens": 10, "output_tokens": 3, "total_tokens": 13}
    value.update(overrides)
    return value


def call(name, arguments, number):
    return {"type": "function_call", "name": name, "arguments": arguments, "call_id": f"tool-{number}"}


def message(text):
    return {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": text}]}


class GovernmentModelTests(unittest.TestCase):
    def execute(self, transport, **kwargs):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        output = Path(self.temporary.name) / "evidence"
        destination, summary = runner.run(model="mock-requested-model", transport=transport, output=output, **kwargs)
        return destination, summary, json.loads((destination / "record.json").read_text())

    def test_query_open_range_and_cite_preserves_public_boundary_and_pending_review(self):
        trial = load_condition_trial("en")
        private_summary = trial.task["reference_solutions"][0]["summary"]
        requests, seen_ids, observed_lines = [], [], []

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            n = len(requests)
            self.assertGreater(timeout, 0)
            if n == 1:
                return response({"type": "reasoning", "id": "reasoning-1", "summary": [],
                                 "encrypted_content": "opaque-continuation"},
                                call("list_documents", "{}", n))
            returned = json.loads(payload["input"][-1]["output"])
            if n == 2:
                seen_ids.extend(d["document_id"] for d in returned["documents"])
                self.assertNotIn("lines", json.dumps(returned))
                self.assertNotIn("passages", json.dumps(returned))
                return response(call("search_documents", json.dumps({"query": "بيان"}), n))
            if n == 3:
                self.assertGreater(returned["total_matches"], 0)
                selected = returned["matches"][0]
                return response(call("read_document", json.dumps({
                    "document_id": selected["document"]["document_id"],
                    "page": selected["page"], "start_line": selected["start_line"],
                    "max_lines": selected["end_line"] - selected["start_line"] + 1}), n))
            observed_lines.extend(returned["lines"])
            identifier = returned["document"]["document_id"]
            citation = (f"[{identifier}#p{returned['page']}:"
                        f"L{returned['start_line']}-L{returned['end_line']}]")
            return response(message("ورد في الوثيقة: «" + returned["lines"][0]["text"] + "». " + citation))

        destination, summary, record = self.execute(transport, trial=trial)
        self.assertEqual(len(seen_ids), 4)
        self.assertGreater(len(observed_lines), 0)
        self.assertEqual(summary["termination"], "final")
        self.assertEqual(summary["evaluation_status"], "pending_review")
        self.assertIsNone(summary["task_success"])
        self.assertEqual(record["run_type"], "mocked_model_agent")
        self.assertEqual(record["model"]["requested"], "mock-requested-model")
        self.assertEqual(record["model"]["returned"], ["mock-returned-model"])
        self.assertEqual(record["metrics"]["input_tokens"], 40)
        self.assertEqual(record["metrics"]["output_tokens"], 12)
        self.assertEqual(record["metrics"]["total_tokens"], 52)
        self.assertIsNone(record["metrics"]["cost_usd"])
        serialized = json.dumps(requests, ensure_ascii=False)
        self.assertNotIn(private_summary, serialized)
        self.assertNotIn("reference_solutions", serialized)
        self.assertNotIn("answer_correctness", serialized)
        self.assertNotIn('"passages":', serialized)
        self.assertNotIn("#E1", serialized)
        initial = json.loads((destination / "public_initial.json").read_text())
        self.assertEqual(set(initial), {"agent_input", "policy", "tools", "protocol", "messages"})
        self.assertEqual(requests[0]["input"], [
            {"role": "developer", "content": runner._runtime_message(initial["protocol"])},
            {"role": "user", "content": initial["agent_input"]["user_request"]},
        ])
        self.assertNotIn("DGCS-ELECTRONIC-20261025", json.dumps(requests[0]))
        self.assertEqual(requests[0]["instructions"], initial["policy"])
        self.assertNotIn(initial["policy"], [item["content"] for item in requests[0]["input"]])
        self.assertNotIn("agent_input", json.dumps(requests[0]))
        self.assertNotIn("reference.json", json.dumps(requests[0]))
        self.assertEqual({t["name"] for t in requests[0]["tools"]}, runner.ALLOWED_TOOLS)
        self.assertTrue(all(r["instructions"] == initial["policy"] and r["store"] is False
                            and r["parallel_tool_calls"] is False for r in requests))
        self.assertIn("opaque-continuation", json.dumps(requests[1]["input"]))
        self.assertEqual(requests[1]["input"][-1]["call_id"], "tool-1")
        template = json.loads((destination / "review.template.json").read_text())
        self.assertEqual(template["review_kind"], "human")
        self.assertEqual(template["reviewer"], "")
        self.assertEqual(template["run_digest"], digest_record(record))
        self.assertTrue(all(v["passed"] is None for v in template["checks"].values()))
        self.assertIsNone(template["quality"]["clarity"])
        manifest = json.loads((destination / "manifest.json").read_text())
        self.assertTrue(any(name.endswith("leaflet.pdf") for name in manifest["sha256"]))
        self.assertIn("domains/government/scenarios/lb_civil_extract_inquiry/full_sources.json",
                      manifest["sha256"])
        self.assertIn("domains/government/scenarios/lb_civil_extract_inquiry/full_corpus.py",
                      manifest["sha256"])
        self.assertTrue(manifest["input_files_unchanged_during_run"])
        evaluation = json.loads((destination / "evaluation.pending.json").read_text())
        for check_id, result in evaluation["checks"].items():
            if result["method"] == "deterministic":
                self.assertTrue(result["passed"], (check_id, result))

    def test_malformed_arguments_and_unknown_tool_are_observed_not_executed_or_silently_retried(self):
        requests = []
        responses = [response(call("read_document", "not valid json", 1)),
                     response(call("run_shell", '{"command":"touch /tmp/forbidden"}', 2)),
                     response(message("لم أتمكن من جمع الأدلة المطلوبة."))]

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            return responses[len(requests) - 1]

        _, summary, record = self.execute(transport)
        self.assertEqual(len(requests), 3)
        self.assertEqual(summary["tool_calls"], 2)
        self.assertEqual(json.loads(requests[1]["input"][-1]["output"])["error"]["code"], "INVALID_ARGUMENTS")
        self.assertEqual(json.loads(requests[2]["input"][-1]["output"])["error"]["code"], "UNKNOWN_TOOL")
        self.assertEqual(record["initial_state"], record["final_state"])

    def test_task1_cannot_call_the_superseded_passage_tools(self):
        requests = []
        replies = [response(call("read_source_document", '{"source_id":"DGCS-ELECTRONIC-20261025"}', 1)),
                   response(message("لم تتوفر هذه الأداة."))]

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            return replies[len(requests) - 1]

        _, _, record = self.execute(transport)
        self.assertEqual(json.loads(requests[1]["input"][-1]["output"])["error"]["code"], "UNKNOWN_TOOL")
        self.assertEqual({tool["name"] for tool in requests[0]["tools"]},
                         {"list_documents", "search_documents", "read_document"})
        self.assertEqual(record["initial_state"], record["final_state"])

    def test_navigation_line_can_be_cited_without_becoming_a_correct_answer(self):
        requests = []

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            if len(requests) == 1:
                return response(call("search_documents", json.dumps({"query": "اتصل بنا"}), 1))
            result = json.loads(payload["input"][-1]["output"])
            selected = next((window, line) for window in result["matches"]
                            for line in window["lines"] if "اتصل بنا" in line["text"])
            window, line = selected
            citation = (f"[{window['document']['document_id']}#p{window['page']}:"
                        f"L{line['line']}-L{line['line']}]")
            return response(message("يوجد رابط «اتصل بنا» في الصفحة. " + citation))

        destination, summary, record = self.execute(transport)
        evaluation = json.loads((destination / "evaluation.pending.json").read_text())
        self.assertTrue(evaluation["checks"]["citation_references"]["passed"])
        self.assertEqual(summary["evaluation_status"], "pending_review")
        self.assertIsNone(summary["task_success"])
        self.assertIsNone(evaluation["checks"]["answer_correctness"]["passed"])
        self.assertEqual([entry["payload"]["name"] for entry in record["trace"]
                          if entry["kind"] == "tool_call"], ["search_documents"])

    def test_all_government_tasks_expose_complete_documents_and_export_current_identity(self):
        self.assertEqual(runner.TASK_BINDINGS["GOV-GI-AE-001-ar"][1],
                         {"list_documents", "search_documents", "read_document"})
        self.assertEqual(runner.TASK_BINDINGS["GOV-TA-EG-001-ar"][1],
                         {"list_documents", "search_documents", "read_document", "read_guide", "save_guide"})
        self.assertEqual(runner.TASK_BINDINGS["GOV-TA-LB-002-ar"][1],
                         {"list_documents", "search_documents", "read_document", "import_source_file",
                          "read_packet", "save_packet"})
        for task_id in ("GOV-GI-AE-001-ar", "GOV-TA-EG-001-ar", "GOV-TA-LB-002-ar"):
            with self.subTest(task_id=task_id):
                destination, summary, record = self.execute(
                    lambda *_: response(message("لم أنفذ أي معاملة.")), task_id=task_id)
                settings = json.loads((destination / "settings.json").read_text())
                manifest = json.loads((destination / "manifest.json").read_text())
                for exported in (record["task"], summary, settings, manifest):
                    self.assertEqual(exported["task_id"], task_id)
                    self.assertEqual(exported["task_version"], record["task"]["task_version"])

    def test_account_error_is_preserved_unscored_without_key_or_raw_error_body(self):
        with patch.dict(runner.os.environ, {"SARJ_TEST_KEY": "unit-test-secret"}, clear=True):
            transport = runner.OpenAITransport("SARJ_TEST_KEY")
        error = HTTPError(runner.RESPONSES_URL, 401, "raw-provider-secret-message", {}, None)
        with patch.object(runner, "_read_response", side_effect=error) as network:
            destination, summary, record = self.execute(transport)
        self.assertEqual(network.call_count, 1)
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertEqual(summary["evaluation_status"], "infrastructure_error")
        self.assertIsNone(record["metrics"]["input_tokens"])
        self.assertEqual(record["metrics"]["agent_inference_attempts"], 1)
        attempt = json.loads((destination / "attempts.json").read_text())[0]
        self.assertEqual(attempt["error"], {"category": "http_error", "http_status": 401})
        audit = "".join(p.read_text() for p in destination.glob("*.json"))
        self.assertNotIn("unit-test-secret", audit)
        self.assertNotIn("raw-provider-secret-message", audit)

    def test_agent_budget_stops_requests_without_an_extra_provider_call(self):
        trial = load_condition_trial("en")
        trial.task["protocol"]["limits"]["max_agent_steps"] = 2
        count = 0

        def transport(payload, timeout):
            nonlocal count
            count += 1
            return response(call("list_documents", "{}", count))

        _, summary, record = self.execute(transport, trial=trial)
        self.assertEqual(count, 2)
        self.assertEqual(record["termination"], "budget_exhausted")
        self.assertEqual(summary["tool_calls"], 2)

    def test_missing_usage_is_unknown_with_observed_subtotal_retained(self):
        _, summary, record = self.execute(lambda payload, timeout: response(message("لا تتوفر لديّ أدلة كافية."), usage=False))
        self.assertIsNone(record["metrics"]["total_tokens"])
        self.assertEqual(record["metrics"]["usage_coverage"], "partial_or_unknown")
        self.assertEqual(summary["evaluation_status"], "pending_review")

    def test_incomplete_output_is_not_a_final_answer_or_automatic_retry(self):
        transport = lambda payload, timeout: response(message("نص غير مكتمل"), status="incomplete",
                                                      incomplete_details={"reason": "max_output_tokens"})
        _, summary, record = self.execute(transport)
        self.assertEqual(summary["model_requests"], 1)
        self.assertEqual(record["termination"], "budget_exhausted")
        self.assertEqual(record["final_answer"], "")

    def test_overlong_final_is_rejected_without_retry_and_preserves_reported_usage(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                trial = load_condition_trial(language)
                limit = trial.task["protocol"]["limits"]["max_message_characters"]
                answer = "ع" * (limit + 1)
                requests = []

                def transport(payload, timeout):
                    requests.append(payload)
                    return response(message(answer))

                destination, summary, record = self.execute(transport, trial=trial, tool_language=language)
                self.assertEqual(len(requests), 1)
                self.assertEqual(summary["model_requests"], 1)
                self.assertEqual(record["termination"], "agent_error")
                self.assertEqual(record["final_answer"], "")
                self.assertFalse(any(entry["kind"] == "final" for entry in record["trace"]))
                self.assertIn("Over-limit final", record["trace"][-1]["payload"]["reason"])
                self.assertEqual(record["metrics"]["total_tokens"], 13)
                self.assertEqual(record["metrics"]["usage_coverage"], "complete")
                self.assertIsNone(summary["task_success"])
                retained = json.loads((destination / "api_calls/001.response.json").read_text())
                self.assertEqual(retained["output"][0]["content"][0]["text"], answer)

    def test_final_at_exact_character_limit_is_accepted_and_empty_core_final_stays_supported(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                trial = load_condition_trial(language)
                answer = "ع" * trial.task["protocol"]["limits"]["max_message_characters"]
                _, summary, record = self.execute(lambda *_: response(message(answer)),
                                                   trial=trial, tool_language=language)
                self.assertEqual(summary["model_requests"], 1)
                self.assertEqual(record["termination"], "final")
                self.assertEqual(record["final_answer"], answer)
                self.assertEqual(record["metrics"]["total_tokens"], 13)
                self.assertIsNone(summary["task_success"])
        trial = load_condition_trial("en")
        trial.finish("")
        self.assertEqual(trial.record()["termination"], "final")
        self.assertEqual(trial.final_answer, "")

    def test_model_preamble_is_logged_before_its_requested_tool_result(self):
        count = 0

        def transport(payload, timeout):
            nonlocal count
            count += 1
            if count == 1:
                return response(message("سأراجع المصادر المتاحة."), call("list_documents", "{}", 1))
            return response(message("راجعت قائمة المصادر فقط."))

        _, _, record = self.execute(transport)
        kinds = [e["kind"] for e in record["trace"]]
        self.assertLess(kinds.index("assistant_message"), kinds.index("tool_call"))
        self.assertLess(kinds.index("tool_call"), kinds.index("tool_result"))

    def test_commentary_phase_continues_until_a_final_answer(self):
        interim = message("سأراجع الوثائق الآن.")
        interim["phase"] = "commentary"
        final = message("لا تثبت القائمة وحدها الإجراءات المطلوبة.")
        final["phase"] = "final_answer"
        replies = [response(interim), response(call("list_documents", "{}", 2)), response(final)]
        requests = []

        def transport(payload, timeout):
            requests.append(payload)
            return replies[len(requests) - 1]

        _, summary, record = self.execute(transport)
        self.assertEqual(summary["model_requests"], 3)
        self.assertEqual(record["final_answer"], final["content"][0]["text"])
        self.assertTrue(any(e["kind"] == "assistant_message" for e in record["trace"]))
        self.assertEqual(requests[1]["input"][-1]["phase"], "commentary")

    def test_changed_inputs_invalidate_an_otherwise_completed_episode(self):
        with patch.object(runner, "_inputs_unchanged", return_value=False):
            _, summary, record = self.execute(lambda *_: response(message("إجابة تحتاج إلى مراجعة.")))
        self.assertFalse(record["input_files_unchanged_during_run"])
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertEqual(summary["evaluation_status"], "infrastructure_error")
        self.assertIsNone(summary["task_success"])

    def test_matched_conditions_preserve_evidence_and_record_exact_selected_interface(self):
        observed = {}
        for language in ("ar", "en"):
            with self.subTest(language=language):
                requests = []

                def transport(payload, timeout):
                    requests.append(deepcopy(payload))
                    number = len(requests)
                    if number == 1:
                        return response(call("list_documents", "{}", number))
                    if number == 2:
                        listing = json.loads(payload["input"][-1]["output"])
                        return response(call("read_document", json.dumps({
                            "document_id": listing["documents"][0]["document_id"]}), number))
                    return response(message("قرأت مصدراً رسمياً، وتحتاج الإجابة الكاملة إلى بقية الأدلة."))

                destination, summary, record = self.execute(transport, tool_language=language)
                metadata = condition_metadata(language)
                initial = json.loads((destination / "public_initial.json").read_text())
                settings = json.loads((destination / "settings.json").read_text())
                manifest = json.loads((destination / "manifest.json").read_text())
                self.assertEqual(record["condition"], metadata)
                self.assertEqual(summary["condition"], metadata)
                self.assertEqual(settings["condition"], metadata)
                self.assertEqual(manifest["condition"], metadata)
                self.assertEqual(record["model_run_settings"]["condition"], metadata)
                self.assertEqual(record["task"]["language"]["tool_descriptions"], language)
                self.assertEqual(record["task"]["language"]["tool_error_messages"], language)
                self.assertEqual(initial["tools"], tools_for_condition(language))
                self.assertEqual(requests[0]["input"][1],
                                 {"role": "user", "content": initial["agent_input"]["user_request"]})
                self.assertEqual(requests[0]["instructions"], initial["policy"])
                for value in (record["task"], metadata, settings, manifest, summary):
                    self.assertNotIn("task_version", value)
                self.assertEqual(settings["prompt_presentation"], runner.PROMPT_PRESENTATION)
                self.assertEqual(settings["adapter_version"], runner.ADAPTER_VERSION)
                self.assertEqual(metadata["tools_sha256"], manifest["sha256"][
                    record["task"]["environment"]["tools_ref"]])
                self.assertEqual(metadata["conditions_sha256"], manifest["sha256"][
                    "domains/government/scenarios/lb_civil_extract_inquiry/conditions.json"])
                for actual, expected in zip(requests[0]["tools"], initial["tools"]):
                    self.assertEqual(actual["name"], expected["name"])
                    self.assertTrue(actual["description"].startswith(expected["description"] + "\n\n"))
                    self.assertIn(runner._json(expected["returns"]), actual["description"])
                    self.assertIn(runner._json(expected["errors"]), actual["description"])
                    self.assertIn(("نوع العملية: " if language == "ar" else "Operation effect: ")
                                  + expected["effect"], actual["description"])
                    self.assertIn("بنية النتيجة" if language == "ar" else "Result schema", actual["description"])
                    self.assertIn("الأخطاء" if language == "ar" else "Errors", actual["description"])
                    self.assertEqual(actual["parameters"], expected["parameters"])
                self.assertEqual(summary["evaluation_status"], "pending_review")
                self.assertIsNone(summary["task_success"])
                self.assertTrue(all(request["instructions"] == initial["policy"] for request in requests))
                observed[language] = (initial, record, requests)

        ar_initial, ar_record, ar_requests = observed["ar"]
        en_initial, en_record, en_requests = observed["en"]
        for field in ("agent_input", "policy", "protocol", "messages"):
            self.assertEqual(ar_initial[field], en_initial[field])
        self.assertEqual(ar_record["task"]["evaluation"], en_record["task"]["evaluation"])
        self.assertEqual(ar_record["initial_state"], en_record["initial_state"])
        self.assertEqual(ar_record["final_state"], en_record["final_state"])
        self.assertNotEqual(ar_initial["tools"], en_initial["tools"])
        self.assertEqual(ar_requests[0]["input"], en_requests[0]["input"])
        self.assertEqual(ar_requests[0]["instructions"], en_requests[0]["instructions"])
        for index in (1, 2):
            self.assertEqual(ar_requests[index]["input"][-1]["output"],
                             en_requests[index]["input"][-1]["output"])
        for record in (ar_record, en_record):
            actual = [e["payload"]["result"] for e in record["trace"] if e["kind"] == "tool_result"]
            self.assertEqual(actual, [json.loads(request["input"][-1]["output"])
                                      for request in observed[record["condition"]["tool_language"]][2][1:]])

    def test_each_condition_localizes_all_ordinary_errors_in_api_payload_and_trace(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                requests = []
                replies = [response(call("read_document", '{"document_id": 17}', 1)),
                           response(call("unoffered_tool", "{}", 2)),
                           response(call("read_document", '{"document_id":"MISSING-SOURCE"}', 3)),
                           response(message("لم أتمكن من استكمال قراءة المصادر المطلوبة."))]

                def transport(payload, timeout):
                    requests.append(deepcopy(payload))
                    return replies[len(requests) - 1]

                _, summary, record = self.execute(transport, tool_language=language)
                expected = error_messages_for(language)
                trace_errors = [e["payload"]["result"]["error"]
                                for e in record["trace"] if e["kind"] == "tool_result"]
                delivered_errors = [json.loads(request["input"][-1]["output"])["error"]
                                    for request in requests[1:]]
                self.assertEqual(trace_errors, delivered_errors)
                self.assertEqual([error["code"] for error in trace_errors],
                                 ["INVALID_ARGUMENTS", "UNKNOWN_TOOL", "NOT_FOUND"])
                for error in trace_errors:
                    self.assertEqual(error["message"], expected[error["code"]])
                    self.assertEqual(error["commit_state"], "not_committed")
                self.assertEqual(summary["tool_calls"], 3)
                self.assertEqual(record["initial_state"], record["final_state"])

    def test_injected_trial_cannot_be_relabelled_as_another_condition(self):
        transport = lambda *_: self.fail("Mismatched condition must not reach transport")
        with self.assertRaisesRegex(ValueError, "language condition"):
            self.execute(transport, trial=load_condition_trial("en"), tool_language="ar")
        for altered in ("tools", "errors", "policy", "unexpected_task_field"):
            with self.subTest(altered=altered):
                trial = load_condition_trial("ar")
                if altered == "tools":
                    trial.tools["list_documents"]["description"] = "Different interface"
                elif altered == "errors":
                    trial.tool_error_messages["NOT_FOUND"] = "Different error prose"
                elif altered == "policy":
                    trial.policy += " Different policy."
                else:
                    trial.task["unexpected_task_field"] = "unregistered-metadata"
                with self.assertRaisesRegex(ValueError, "condition"):
                    self.execute(transport, trial=trial, tool_language="ar")

    def test_cli_requires_explicit_condition_before_accessing_key(self):
        with patch.object(runner, "OpenAITransport") as constructor, redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as caught:
                runner.main(["--live", "--model", "gpt-6-astra"])
        self.assertEqual(caught.exception.code, 2)
        constructor.assert_not_called()

    def test_unsupported_condition_is_rejected_before_accessing_key(self):
        with patch.object(runner, "OpenAITransport") as constructor:
            with self.assertRaisesRegex(ValueError, "ar or en"):
                runner.run(model="mock", live=True, tool_language="fr")
        constructor.assert_not_called()

    def test_cli_requires_live_before_accessing_key(self):
        with patch.object(runner, "OpenAITransport") as constructor, redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as caught:
                runner.main(["--model", "gpt-6-astra", "--tool-language", "ar"])
        self.assertEqual(caught.exception.code, 2)
        constructor.assert_not_called()

    def test_fresh_output_does_not_overwrite_existing_run(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "existing"
            output.mkdir()
            sentinel = output / "keep.txt"
            sentinel.write_text("keep")
            with self.assertRaises(FileExistsError):
                runner.run(model="mock", transport=lambda *_: {}, output=output)
            self.assertEqual(sentinel.read_text(), "keep")


if __name__ == "__main__":
    unittest.main()
