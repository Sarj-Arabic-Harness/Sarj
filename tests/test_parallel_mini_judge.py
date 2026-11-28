import contextlib
import fcntl
import io
import signal
import socket
import threading
import unittest
from unittest.mock import patch

from scripts import evaluate_saved_trials as study
from scripts import judge_mini_with_fallback as runner
from tests import test_mini_judge_fallback as fixtures


class ParallelMiniJudgeTests(unittest.TestCase):
    def execute(self, request, names, *, workers=3, provider_state=None):
        rows = [{"run_id": name} for name in names]
        saved = {}

        def save(row, provider, verdict, receipt):
            self.assertNotIn(row["run_id"], saved)
            self.assertEqual(verdict, row["run_id"])
            saved[verdict] = provider

        with patch.object(runner, "request_one", side_effect=request), \
             patch.object(runner, "credential", return_value="fixture"):
            result = runner.run_parallel(None, rows, workers, save, provider_state)
        return result, saved

    def test_three_requests_overlap_and_every_trial_is_saved_once(self):
        first_three = threading.Barrier(3, timeout=5)
        guard = threading.Lock()
        state = {"active": 0, "peak": 0}
        calls = []

        def request(output, row, provider, key):
            name = row["run_id"]
            with guard:
                calls.append(name)
                state["active"] += 1
                state["peak"] = max(state["active"], state["peak"])
            if name in "abc":
                first_three.wait()
            with guard:
                state["active"] -= 1
            return name, {}

        status, saved = self.execute(request, "abcdefgh")
        self.assertEqual(status, 0)
        self.assertEqual(state["peak"], 3)
        self.assertCountEqual(calls, "abcdefgh")
        self.assertEqual(saved, dict.fromkeys("abcdefgh", "openrouter"))

    def test_fallback_keeps_late_router_success_and_migrates_late_rate_limit(self):
        direct_started = threading.Event()
        first_wave = threading.Barrier(3, timeout=5)
        calls = []
        state = runner.ProviderState()

        def request(output, row, provider, key):
            name = row["run_id"]
            calls.append((provider, name))
            if provider == "openrouter":
                first_wave.wait()
                if name == "a":
                    raise runner.BillingExhausted()
                self.assertTrue(direct_started.wait(5))
                if name == "c":
                    raise runner.TemporaryProviderError("openrouter judge returned HTTP 429", 600)
            else:
                direct_started.set()
            return name, {}

        with patch.object(runner, "pause_for_retry", side_effect=AssertionError):
            status, saved = self.execute(request, "abc", provider_state=state)
        self.assertEqual(status, 0)
        self.assertEqual(saved, {"a": "openai", "b": "openrouter", "c": "openai"})
        self.assertCountEqual(calls, [("openrouter", name) for name in "abc"] +
                              [("openai", name) for name in "ac"])
        self.assertEqual(state.provider, "openai")
        second_status, second_saved = self.execute(request, "d", provider_state=state)
        self.assertEqual((second_status, second_saved), (0, {"d": "openai"}))

    def test_both_exhausted_still_saves_an_inflight_success(self):
        first_wave = threading.Barrier(2, timeout=5)
        direct_exhausted = threading.Event()

        def request(output, row, provider, key):
            name = row["run_id"]
            if provider == "openrouter":
                first_wave.wait()
                if name == "a":
                    raise runner.BillingExhausted()
                self.assertTrue(direct_exhausted.wait(5))
                return name, {}
            direct_exhausted.set()
            raise runner.BillingExhausted()

        result, saved = self.execute(request, "ab", workers=2)
        self.assertEqual((result, saved), (2, {"b": "openrouter"}))

    def test_pause_drains_inflight_and_leaves_unsent_rows_pending(self):
        barrier = threading.Barrier(2, timeout=5)
        stopped = threading.Event()
        calls = []

        def request(output, row, provider, key):
            name = row["run_id"]
            calls.append(name)
            barrier.wait()
            if name == "a":
                signal.getsignal(signal.SIGINT)(signal.SIGINT, None)
                stopped.set()
            self.assertTrue(stopped.wait(5))
            return name, {}

        original_handler = signal.getsignal(signal.SIGINT)
        result, saved = self.execute(request, "abcdef", workers=2)
        self.assertEqual((result, saved), (130, dict.fromkeys("ab", "openrouter")))
        self.assertCountEqual(calls, "ab")
        self.assertIs(signal.getsignal(signal.SIGINT), original_handler)


class ParallelWorkerIntegrationTests(unittest.TestCase):
    setUp = fixtures.MiniJudgeFallbackTests.setUp
    make_trial = fixtures.MiniJudgeFallbackTests.make_trial
    invoke = fixtures.MiniJudgeFallbackTests.invoke
    run_worker = fixtures.MiniJudgeFallbackTests.run_worker
    native_verdicts = fixtures.MiniJudgeFallbackTests.native_verdicts

    def test_trial_filter_validates_membership_and_reuses_saved_results(self):
        rows = study.load_rows(self.output)
        wanted = rows[-1]["run_id"]
        self.https.return_value.getresponse.side_effect = [fixtures.response()]
        with self.assertRaises(ValueError):
            runner.run(self.output, execute=True, only_run_ids={wanted, "absent"})
        self.assertEqual(self.https.call_count, 0)
        with contextlib.redirect_stdout(io.StringIO()):
            for _ in range(2):
                self.assertEqual(runner.run(self.output, execute=True, workers=3, limit=1,
                                            only_run_ids={wanted}), 0)
        self.assertEqual(self.https.call_count, 1)
        self.assertEqual(set(self.native_verdicts("openrouter", runner.MODELS["openrouter"])), {wanted})

    def test_reporting_respects_active_worker_lock(self):
        with (self.output / "mini-judge.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            result = self.run_worker("--report-only", expected_exit=1)
        self.assertIn("already holds a run lock", result)
        self.assertEqual(self.https.call_count, 0)

    def test_dns_failure_only_discloses_generic_message(self):
        self.https.return_value.getresponse.side_effect = socket.gaierror("private provider detail")
        message = self.run_worker("--execute", expected_exit=1)
        self.assertIn("Could not resolve the judge provider", message)
        self.assertNotIn("private provider detail", message)


if __name__ == "__main__":
    unittest.main()
