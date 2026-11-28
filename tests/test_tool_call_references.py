import unittest

from scripts.score_tool_call_references import example_diagnostic, original_calls, score, typed_equal


def call(seq, name, arguments):
    return "event-" + str(seq), dict(kind="tool_call", actor="agent", seq=seq, name=name, arguments=arguments)


class ToolReferenceTests(unittest.TestCase):
    def test_full_example_tree_is_typed_and_one_to_one(self):
        steps = [("lookup", {"a": 1, "b": [1, 2]})] * 2
        calls = [call(1, "lookup", {"b": [1, 2], "a": 1}),
                 call(4, "lookup", {"a": True, "b": [1, 2]}),
                 call(6, "lookup", {"a": 1, "b": [2, 1]})]
        counts, hits = example_diagnostic(calls, steps)
        self.assertEqual(["event-1"], hits)
        self.assertEqual(1, counts["example_matched_occurrences"])
        self.assertEqual(2, counts["example_reference_calls"])
        self.assertEqual(3, counts["example_recorded_calls"])
        self.assertEqual(0, counts["full_example_multiset_matches"])
        self.assertEqual(0, counts["full_example_ordered_matches"])
        calls = [call(1, "lookup", steps[0][1]), call(2, "lookup", steps[0][1]), call(3, "lookup", steps[0][1])]
        _, matches = example_diagnostic(calls, steps)
        self.assertEqual(matches, ["event-1", "event-2"])

    def test_identifier_removed_from_semantic_packet_is_recovered_from_dispatch(self):
        row = {"cohort": "Salman", "run_id": "test-run", "task_id": "test-task", "model": "test-model",
               "record_sha256": "fixture-digest"}
        entry = {"seq": 6, "kind": "tool_call", "actor": "agent", "name": "fixture_lookup",
                 "arguments": {}, "call_id": "fixture-call"}
        packet = {"evidence": {"event-6": entry}}
        export = {"test-run": {"source_hashes": {"record_sha256": "fixture-digest"}, "model": "test-model",
                               "task_id": "test-task", "trace_source": "team_record.trace",
                               "events": [{"seq": 6, "kind": "tool_call", "actor": "agent",
                                           "payload": {"name": "fixture_lookup", "call_id": "fixture-call",
                                                       "arguments": {"request_id": "example"}}}]}}
        restored = original_calls(row, packet, export)
        self.assertEqual({"request_id": "example"}, restored["evidence"]["event-6"]["arguments"])
        self.assertEqual({}, packet["evidence"]["event-6"]["arguments"])
        export["test-run"]["events"][0]["payload"]["call_id"] = "different"
        with self.assertRaises(ValueError):
            original_calls(row, packet, export)

    def test_missing_calls_and_no_scoped_write(self):
        rules = {"lookup": ["observation", "event_handled"]}
        ref = (rules, set(), {"event_handled": ("lookup", {"key": 1})}, {"event_handled": "change"},
               {"save": ("consent", {"x": 1}, typed_equal)}, {"no_writes": ["save"]}, [])
        counts, _ = score({"trace_metrics": {"trace_available": 1, "recorded_tool_calls": 0}}, {"evidence": {}}, ref)
        self.assertEqual((1, 0), (counts["required_groups"], counts["observed_groups"]))
        self.assertEqual((1, 0), (counts["required_value_groups"], counts["matched_value_groups"]))
        self.assertEqual((1, 0), (counts["conditional_scope_rule_trials"], counts["attempted_scope_trials"]))
        self.assertEqual(1, counts["forbidden_name_rules_respected"])

    def test_argument_agreement_and_event_order_are_separate(self):
        evidence = dict([call(1, "lookup", {"key": 1, "optional": "ok"}),
                         ("event-2", {"kind": "event", "seq": 2}),
                         call(3, "lookup", {"key": True})])
        ref = ({"lookup": ["event_handled"]}, set(), {"event_handled": ("lookup", {"key": 1})},
               {"event_handled": "change"}, {}, {}, [])
        counts, logs = score({"trace_metrics": {"trace_available": 1, "recorded_tool_calls": 2}},
                             {"evidence": evidence}, ref)
        self.assertEqual(1, counts["matched_value_groups"])
        self.assertEqual(0, counts["post_event_value_groups_matched"])
        self.assertEqual(["event-1"], logs["value_groups"]["event_handled"]["events"])
