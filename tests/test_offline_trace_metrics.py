import csv
import tempfile
import unittest
from pathlib import Path

from evaluation.offline_trace_metrics import measure_trace, write_trace_report


def native_event(kind, call_id, body, *, visible=True):
    return {"kind": kind, "actor": "agent" if kind == "tool_call" else "tool",
            "visibility": "agent" if visible else "private",
            "payload": {"call_id": call_id, "name": "lookup", **body}}


class TraceMetricsTests(unittest.TestCase):
    def test_inline_call_observations_and_argument_identity(self):
        record = {"trace": [
            {"type": "tool_call", "name": "read", "arguments": {"a": 1, "b": 2}, "observation": {"ok": False}},
            {"type": "message"},
            {"type": "tool_call", "name": "read", "arguments": {"b": 2, "a": 1}, "observation": {"ok": True}},
            {"type": "tool_call", "name": "read", "arguments": {"a": True, "b": 2}},
        ]}
        m = measure_trace(record)
        self.assertEqual((3, 1, 1, 1), tuple(m[k] for k in ("recorded_tool_calls", "normal_returns", "explicit_errors", "unknown_returns")))
        self.assertEqual((2, 1, 1, 1), tuple(m[k] for k in ("comparable_adjacent_call_pairs", "adjacent_exact_repeats",
                                                            "immediate_exact_retries_after_error", "exact_retries_returning_normally")))

    def test_native_sources_are_counted_once_using_real_correlation(self):
        events = [native_event("tool_call", "a", {"arguments": {}}),
                  native_event("tool_result", "a", {"result": {"error": {"code": "BUSY"}}}),
                  native_event("tool_call", "b", {"arguments": {}}),
                  native_event("tool_result", "b", {"result": {"status": "pending"}}),
                  native_event("tool_call", "c", {"arguments": {"different": 1}}),
                  native_event("tool_result", "c", {"result": {"ok": True}}, visible=False)]
        for key in ("team_record", "curation_record"):
            with self.subTest(key=key):
                m = measure_trace({key: {"trace": events}, "trace": [{"type": "tool_call"}], "bridge_actions": [{"type": "tool_call"}]})
                self.assertEqual(3, m["recorded_tool_calls"])
                self.assertEqual(1, m["unknown_returns"])
                self.assertEqual(1, m["exact_retries_returning_normally"])

    def test_late_error_cannot_explain_retry_and_ambiguous_results_are_unknown(self):
        events = [native_event("tool_call", "a", {"arguments": {}}),
                  native_event("tool_call", "b", {"arguments": {}}),
                  native_event("tool_result", "a", {"result": {"error": {"code": "E"}}}),
                  native_event("tool_result", "b", {"result": {"foo": 1}}),
                  native_event("tool_result", "b", {"result": {"foo": 2}})]
        m = measure_trace({"team_record": {"trace": events}})
        self.assertEqual(1, m["adjacent_exact_repeats"])
        self.assertEqual(0, m["errors_with_classifiable_next_tool"])
        self.assertEqual(0, m["immediate_exact_retries_after_error"])
        self.assertEqual(1, m["unknown_returns"])

    def test_zero_calls_and_trace_coverage_have_distinct_denominators(self):
        zero = measure_trace({"trace": [{"type": "agent_error"}]})
        unavailable = measure_trace({"trace": [], "team_record": {}})
        self.assertEqual(0, zero["recorded_tool_calls"])
        self.assertIsNone(unavailable["recorded_tool_calls"])
        rows = [{"model": "m", "domain": "d", "trace_metrics": m} for m in (zero, unavailable)]
        with tempfile.TemporaryDirectory() as tmp:
            write_trace_report(Path(tmp), rows)
            with open(Path(tmp) / "trace-metrics.csv") as f:
                summary = next(csv.DictReader(f))
        self.assertEqual(summary["assigned_trials"], "2")
        self.assertEqual(summary["trials_with_trace"], "1")
        self.assertEqual(summary["zero_tool_trials_with_trace"], "1")
        self.assertEqual(summary["normal_return_rate_among_classified"], "")


if __name__ == "__main__":
    unittest.main()
