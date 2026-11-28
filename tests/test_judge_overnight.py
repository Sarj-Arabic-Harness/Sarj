import contextlib
import fcntl
import io
import signal
import unittest
from datetime import datetime, timedelta, timezone
from threading import Barrier
from unittest.mock import patch

from scripts import judge_semantic_trials as runner
from tests import test_judge_semantic_trials as fixtures


class OvernightTests(unittest.TestCase):
    setUp = fixtures.SemanticRunnerTests.setUp

    def run_worker(self, camp, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()):
            return camp.run(True, kwargs.pop("workers", 1), **kwargs)

    @staticmethod
    def status(camp):
        return runner.study.read_json(camp.folder / "worker-status.json")

    def test_recovers_on_same_provider_and_never_resends_a_saved_trial(self):
        camp = runner.Campaign(self.source)
        calls = []
        backoffs = []

        def judge(packet, provider, key, ledger, **opts):
            calls.append(provider)
            if len(calls) == 1:
                raise runner.worker.BillingExhausted()
            if 3 <= len(calls) <= 6:
                raise runner.TransientConnectionError("before sending")
            return fixtures.verdict(), {}

        def pause(seconds, stop):
            marker = self.status(camp)
            if marker["status"] == "backoff":
                backoffs.append((seconds, marker["provider"], marker["processed"]))
                with (camp.folder.parent / "run.lock").open() as f, self.assertRaises(BlockingIOError):
                    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)

        with patch.object(runner.worker, "request_packet", side_effect=judge), \
                patch.object(runner.worker, "pause_for_retry", side_effect=pause):
            self.assertEqual(self.run_worker(camp, overnight=True), 0)
        self.assertEqual(calls, ["openrouter"] + ["openai"] * 6)
        self.assertEqual(backoffs, [(60, "openai", 1)])
        self.assertEqual(self.status(camp)["status"], "completed")
        self.assertEqual(len(camp.load_records()), 2)

    def test_deliberate_stop_during_recovery_cancels_future_dispatch(self):
        camp = runner.Campaign(self.source)
        def stop_in_backoff(delay, event):
            if self.status(camp)["status"] == "backoff":
                signal.raise_signal(signal.SIGINT)
        with patch.object(runner.worker, "request_packet", side_effect=runner.TransientConnectionError("before sending")) as judge, \
                patch.object(runner.worker, "pause_for_retry", side_effect=stop_in_backoff):
            self.assertEqual(self.run_worker(camp, overnight=True), 130)
        self.assertEqual(judge.call_count, 4)
        self.assertEqual(self.status(camp)["status"], "stopped_by_signal")

    def test_outage_budget_is_bounded_and_long_retry_after_is_respected(self):
        camp = runner.Campaign(self.source)
        for wait, expected_calls in [(0, 8), (3601, 1)]:
            with self.subTest(wait=wait), patch.object(runner, "OVERNIGHT_RETRY_DELAYS", (1,)), \
                    patch.object(runner.worker, "pause_for_retry"), \
                    patch.object(runner.worker, "request_packet",
                                 side_effect=runner.worker.TemporaryProviderError(
                                     "openrouter judge returned HTTP 429", wait)) as judge:
                with self.assertRaises(runner.worker.TemporaryProviderError):
                    self.run_worker(camp, overnight=True)
                self.assertEqual(judge.call_count, expected_calls)
                self.assertEqual(self.status(camp)["status"], "recovery_exhausted")

    def test_monitor_can_consume_only_exact_current_transient_stop(self):
        camp = runner.Campaign(self.source)
        def transient_after_switch(packet, provider, key, ledger, **opts):
            if provider == "openrouter":
                raise runner.worker.BillingExhausted()
            raise runner.TransientConnectionError("before sending")

        with patch.object(runner.worker, "request_packet", side_effect=transient_after_switch), \
                patch.object(runner.worker, "pause_for_retry"), self.assertRaises(runner.TransientConnectionError):
            self.run_worker(camp)
        marker = self.status(camp)
        self.assertEqual((marker["status"], marker["provider"]), ("retryable_stop", "openai"))
        path = camp.folder / "worker-status.json"
        with patch.object(runner.worker, "request_packet", return_value=(fixtures.verdict(), {})) as judge:
            for changed, token in [({}, "other-token"), ({"processed": 99}, marker["run_token"]),
                                   ({"status": "funds_exhausted"}, marker["run_token"]),
                                   ({"updated_at": (datetime.now(timezone.utc)-timedelta(days=1)).isoformat()},
                                    marker["run_token"])]:
                previous = dict(marker, **changed)
                runner.study.atomic_json(path, previous)
                with self.assertRaises(ValueError):
                    self.run_worker(camp, overnight=True, resume_transient=token)
                self.assertEqual(self.status(camp), previous)
            judge.assert_not_called()
            runner.study.atomic_json(path, marker)
            self.assertEqual(self.run_worker(camp, overnight=True, resume_transient=marker["run_token"]), 0)
            self.assertEqual([c.args[1] for c in judge.call_args_list], ["openai", "openai"])
            with self.assertRaises(ValueError):
                self.run_worker(camp, overnight=True, resume_transient=marker["run_token"])

    def test_permanent_errors_win_over_transient_during_drain(self):
        camp = runner.Campaign(self.source)
        barrier = Barrier(2)
        errors = iter((runner.worker.TemporaryProviderError("openrouter judge returned HTTP 503", 301),
                       ValueError("unexpected packet state")))
        def judge(*args, **kwargs):
            exc = next(errors)
            barrier.wait(timeout=5)
            raise exc
        with patch.object(runner.worker, "request_packet", side_effect=judge), \
                patch.object(runner.worker, "pause_for_retry") as wait, self.assertRaisesRegex(ValueError, "unexpected"):
            self.run_worker(camp, overnight=True, workers=2)
        wait.assert_not_called()
        self.assertEqual(self.status(camp)["status"], "review_required")
