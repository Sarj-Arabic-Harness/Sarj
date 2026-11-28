import contextlib
import copy
import io
import json
from pathlib import Path
import signal
import tempfile
from threading import Barrier
import unittest
from unittest.mock import patch

from scripts import judge_semantic_trials as runner


class FixtureScope:
    def __init__(self, directory):
        pass

    def project(self, row, packet):
        scoped = dict(packet)
        scoped["checks"] = {k: v for k, v in packet["checks"].items() if k == "interpret"}
        return scoped


def verdict():
    return {"checks": {"interpret": {"verdict": "pass", "reason": "Supported by the response.",
                                    "evidence_ids": ["reviewed"]}}, "quality": {}}


class SemanticRunnerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name)
        (self.source / "packets").mkdir()
        rows = []
        for name in ("first", "other", "deferred"):
            packet = {"checks": {"mechanical": {"rule": "Transaction count matches."}}, "quality": {},
                      "evidence": {"reviewed": {"kind": "final", "content": "fixture"}}}
            if name != "deferred":
                packet["checks"]["interpret"] = {"rule": "Reply explains the user's concern."}
            path = self.source / "packets" / (name + ".json")
            runner.study.atomic_json(path, packet)
            rows.append({"run_id": name, "termination": "final", "packet_sha256": runner.study.file_hash(path),
                         "model": "agent-fixture"})
        rows.append({"run_id": "excluded", "termination": "infrastructure_error", "model": "agent-fixture"})
        runner.study.atomic_json(self.source / "rows.json", rows)
        runner.study.atomic_json(self.source / "study.json", {
            "scope": "all", "rows_sha256": runner.study.file_hash(self.source / "rows.json"),
            "assigned_trials": 4, "packets": 3, "infrastructure_excluded": 1,
        })
        self.addCleanup(patch.stopall)
        patch.object(runner.offline_semantic_scope, "SemanticScope", FixtureScope).start()
        patch.object(runner.worker, "credential", return_value="fixture").start()

    def run_campaign(self, campaign, **opts):
        with contextlib.redirect_stdout(io.StringIO()):
            return campaign.run(opts.get("execute", True), 1, opts.get("limit"))

    def test_filters_dispatch_and_resumes_without_old_all_rule_files(self):
        def judge(packet, provider, key, ledger, *, classify_timeouts):
            self.assertTrue(classify_timeouts)
            self.assertEqual(set(packet["checks"]), {"interpret"})
            return verdict(), {"cost_usd": 0.003}
        camp = runner.Campaign(self.source)
        past = self.source / "judgments" / "all-rule-version"
        past.mkdir(parents=True)
        (past / "first.json").write_text("{}")
        with patch.object(runner.worker, "request_packet", side_effect=judge) as calls:
            self.assertEqual(self.run_campaign(camp, execute=False), 0)
            self.assertFalse(camp.folder.exists())
            self.assertEqual(self.run_campaign(camp, limit=1), 0)
            self.assertEqual(self.run_campaign(runner.Campaign(self.source)), 0)
            self.assertEqual(self.run_campaign(runner.Campaign(self.source)), 0)
            self.assertEqual(calls.call_count, 2)
        summary = runner.study.read_json(camp.folder / "summary.json")
        self.assertEqual(summary["receipted_total_cost_usd"], 0.006)
        self.assertEqual(summary["by_model"]["agent-fixture"]["semantic_trials"], 2)
        self.assertEqual(summary["all_items_deferred_trials"], 1)
        self.assertEqual(summary["infrastructure_excluded"], 1)
        record = camp.load_records()["first"]
        self.assertNotEqual(record["semantic_packet_sha256"], record["packet_sha256"])
        self.assertEqual(record["status"], "provisional")
        self.assertEqual((past / "first.json").read_text(), "{}")

    def test_two_invalid_malformed_responses_hold_one_trial_only_and_persist(self):
        calls = [json.JSONDecodeError("private response", "", 0), ValueError("Missing judge JSON content"),
                 (verdict(), {})]
        camp = runner.Campaign(self.source)
        with patch.object(runner.worker, "request_packet", side_effect=calls) as judge:
            self.assertEqual(self.run_campaign(camp), 0)
            self.assertEqual(self.run_campaign(runner.Campaign(self.source)), 0)
            self.assertEqual(judge.call_count, 3)
        records = camp.load_records()
        self.assertEqual({r["status"] for r in records.values()}, {"provisional", "invalid_for_human_review"})
        invalid = next(r for r in records.values() if "attempts" in r)
        self.assertEqual(len(invalid["attempts"]), 2)
        self.assertNotIn("private response", str(invalid))
        self.assertEqual(camp.summary(records)["items_for_human_review"], 1)

    def test_manual_rejection_pass_preserves_timeout_and_only_retries_once(self):
        for second_pass in ("accepted", "invalid", "timed_out"):
            with self.subTest(second_pass=second_pass):
                camp = runner.Campaign(self.source)
                camp.folder = camp.folder / second_pass
                invalid = ValueError("Missing judge JSON content")
                with patch.object(runner.worker, "request_packet", side_effect=[
                    invalid, invalid, runner.AmbiguousSubmissionTimeout()
                ]):
                    camp.run(True, 1)
                original = camp.load_records()
                rejected = next(name for name, r in original.items() if r["status"] == "invalid_for_human_review")
                held = next(name for name in original if name != rejected)
                outcomes = {"accepted": [(verdict(), {"cost_usd": 0.01})],
                            "invalid": [invalid, invalid], "timed_out": [runner.AmbiguousSubmissionTimeout()]}
                with patch.object(runner.worker, "request_packet", side_effect=outcomes[second_pass]) as call:
                    camp.run(False, 1, retry_rejected=True)
                    call.assert_not_called()
                    camp.run(True, 1, retry_rejected=True)
                    camp.run(True, 1, retry_rejected=True)
                    self.assertEqual(call.call_count, len(outcomes[second_pass]))
                saved = camp.load_records()
                self.assertEqual(saved[held], original[held])
                self.assertEqual(saved[rejected]["retry_round"], 1)
                expected = {"accepted": "provisional", "invalid": "invalid_for_human_review",
                            "timed_out": "timeout_unconfirmed"}
                self.assertEqual(saved[rejected]["status"], expected[second_pass])
                archive = camp.folder / "original-rejections" / (rejected + ".json")
                self.assertEqual(runner.study.read_json(archive), original[rejected])

    def test_resume_between_second_rejection_and_terminal_checkpoint(self):
        camp = runner.Campaign(self.source)
        with patch.object(runner.worker, "request_packet", side_effect=ValueError("Unknown check verdict")):
            self.assertEqual(self.run_campaign(camp, limit=1), 0)
        job = next(job for job in camp.jobs.values() if camp.attempts_path(job).exists())
        # Stop between writing the second rejection and saving the coordinator's terminal marker.
        camp.record_path(job).unlink()
        with patch.object(runner.worker, "request_packet") as judge:
            judge.return_value = (verdict(), {})
            self.assertEqual(self.run_campaign(camp), 0)
            self.assertEqual(judge.call_count, 1)

    def test_a_first_invalid_response_counts_across_interrupt_and_restart(self):
        camp = runner.Campaign(self.source)

        def pause_after_invalid(*args, **kwargs):
            signal.getsignal(signal.SIGINT)(signal.SIGINT, None)
            raise ValueError("Missing judge JSON content")

        with patch.object(runner.worker, "request_packet", side_effect=pause_after_invalid):
            self.assertEqual(self.run_campaign(camp, limit=1), 130)
        self.assertFalse(camp.load_records())
        camp = runner.Campaign(self.source)
        with patch.object(runner.worker, "request_packet", side_effect=ValueError("Missing judge JSON content")) as judge:
            self.assertEqual(self.run_campaign(camp, limit=1), 0)
            self.assertEqual(judge.call_count, 1)
        self.assertEqual(camp.summary(camp.load_records())["invalid_trials_for_human_review"], 1)

    def test_accepted_abstention_is_a_human_review_item(self):
        vote = copy.deepcopy(verdict())
        vote["checks"]["interpret"].update(verdict="insufficient_evidence", evidence_ids=[])
        camp = runner.Campaign(self.source)
        with patch.object(runner.worker, "request_packet", return_value=(vote, {})):
            self.assertEqual(self.run_campaign(camp), 0)
        report = camp.summary(camp.load_records())
        self.assertEqual(report["items_for_human_review"], 2)
        self.assertEqual(report["provisional_unflagged_items"], 0)

    def test_billing_exhaustion_switches_once_then_pauses_without_invalid_flags(self):
        calls = []

        def reject_or_finish(packet, provider, key, ledger, *, classify_timeouts):
            calls.append(provider)
            if len(calls) == 2:
                return verdict(), {"id": "chatcmpl-example"}
            raise runner.worker.BillingExhausted()

        camp = runner.Campaign(self.source)
        with patch.object(runner.worker, "request_packet", side_effect=reject_or_finish):
            self.assertEqual(self.run_campaign(camp), 2)
        self.assertEqual(calls, ["openrouter", "openai", "openai"])
        summary = camp.summary(camp.load_records())
        self.assertEqual(summary["pending_trials"], 1)
        self.assertEqual(summary["accepted_calls_without_price"], 1)
        self.assertEqual(summary["invalid_trials_for_human_review"], 0)

    def test_unconfirmed_timeout_is_saved_before_return_and_skipped_on_resume(self):
        camp = runner.Campaign(self.source)
        with patch.object(runner.worker, "request_packet", side_effect=runner.AmbiguousSubmissionTimeout()), \
             patch.object(camp, "checkpoint", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                self.run_campaign(camp, limit=1)
        record, = camp.load_records().values()
        self.assertEqual(record["status"], "timeout_unconfirmed")
        self.assertNotIn("receipt", record)
        self.assertNotIn("verdict", record)
        with patch.object(runner.worker, "request_packet", return_value=(verdict(), {"cost_usd": 0.2})) as judge:
            self.assertEqual(self.run_campaign(runner.Campaign(self.source)), 0)
            self.assertEqual(judge.call_count, 1)
        report = camp.summary(camp.load_records())
        self.assertEqual(report["unconfirmed_timeout_trials"], 1)
        self.assertEqual(report["items_awaiting_reconciliation"], 1)
        self.assertEqual(report["items_for_human_review"], 0)
        self.assertEqual(report["receipted_total_cost_usd"], 0.2)
        self.assertEqual(report["provisional_verdicts"], 1)

    def test_concurrent_timeouts_drain_active_jobs_and_pause(self):
        camp = runner.Campaign(self.source)
        barrier = Barrier(2)
        def wait_for_both_then_timeout(*args, **kwargs):
            barrier.wait(timeout=5)
            raise runner.AmbiguousSubmissionTimeout()
        with patch.object(runner, "MAX_UNCONFIRMED_IN_A_ROW", 1), \
             patch.object(runner.worker, "request_packet", side_effect=wait_for_both_then_timeout) as judge, \
             contextlib.redirect_stdout(io.StringIO()), self.assertRaises(runner.RepeatedSubmissionTimeouts):
            camp.run(True, 2)
        self.assertEqual(judge.call_count, 2)
        report = runner.study.read_json(camp.folder / "summary.json")
        self.assertEqual(report["unconfirmed_timeout_trials"], 2)
        self.assertEqual(report["pending_trials"], 0)
        self.assertEqual(report["provisional_verdicts"], 0)

    def test_pre_submission_timeout_retries_same_provider(self):
        camp = runner.Campaign(self.source)
        with patch.object(runner.worker, "request_packet", side_effect=[
            runner.worker.TemporaryProviderError("connection timed out"), (verdict(), {})]) as judge, \
             patch.object(runner.worker, "pause_for_retry"):
            self.assertEqual(self.run_campaign(camp, limit=1), 0)
        self.assertEqual([call.args[1] for call in judge.call_args_list], ["openrouter", "openrouter"])
        self.assertEqual(camp.summary(camp.load_records())["unconfirmed_timeout_trials"], 0)

    def test_systemic_invalid_outputs_stop_dispatch_and_keep_the_failed_checkpoints(self):
        camp = runner.Campaign(self.source)
        with patch.object(runner, "MAX_INVALID_TRIALS_IN_A_ROW", 1), \
             patch.object(runner.worker, "request_packet", side_effect=ValueError("Missing judge JSON content")) as judge:
            with self.assertRaises(runner.SystemicInvalidResponses):
                self.run_campaign(camp)
        self.assertEqual(judge.call_count, 2)
        summary = runner.study.read_json(camp.folder / "summary.json")
        self.assertEqual(summary["invalid_trials_for_human_review"], 1)
        self.assertEqual(summary["pending_trials"], 1)
