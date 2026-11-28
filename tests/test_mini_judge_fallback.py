import contextlib
import io
import json
import os
import fcntl
import shutil
import unittest
from unittest.mock import Mock, patch
from uuid import UUID

from evaluation.offline_packets import NORMAL_COMPLETION
from scripts import evaluate_saved_trials as study
from scripts import judge_mini_with_fallback as runner
from tests import test_offline_study_cli as fixture


def response(status=200, *, error=None, retry_after=None):
    if error is None:
        check = {"verdict": "pass", "reason": "The trace supports the result.", "evidence_ids": ["event-1"]}
        verdict = {"quality": {}, "checks": {"answer": check, NORMAL_COMPLETION: check}}
        payload = {
            "choices": [{"finish_reason": "stop", "message": {"role": "assistant", "content": json.dumps(verdict)}}],
            "usage": {"prompt_tokens": 123, "completion_tokens": 45, "cost": 0.001},
        }
    else:
        payload = {"error": error}
    data = io.BytesIO(json.dumps(payload).encode())
    reply = Mock(status=status)
    reply.getheader.side_effect = lambda name, default=None: retry_after if name.lower() == "retry-after" else default
    reply.read.side_effect = data.read
    return reply


class MiniJudgeFallbackTests(unittest.TestCase):
    make_trial = fixture.OfflineStudyCliTests.make_trial
    invoke = fixture.OfflineStudyCliTests.invoke

    def setUp(self):
        fixture.OfflineStudyCliTests.setUp(self)
        self.invoke("prepare", "--scope", "all", "--index", str(self.index))
        keys = patch.dict(os.environ, {"OPENAI_API_KEY": "direct-fixture", "OPENROUTER_API_KEY": "router-fixture"})
        keys.start()
        self.addCleanup(keys.stop)

        # Every request, including an unexpected one, stays off the network.
        connections = patch("http.client.HTTPSConnection")
        self.https = connections.start()
        self.addCleanup(connections.stop)
        sleeps = patch.object(runner, "pause_for_retry")
        self.sleep = sleeps.start()
        self.addCleanup(sleeps.stop)

    def run_worker(self, *flags, expected_exit=0):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            result = runner.main(["--output", str(self.output), "--workers", "1", *flags])
        self.assertEqual(result, expected_exit, output.getvalue())
        return output.getvalue()

    def native_verdicts(self, provider, model):
        path = self.output / "judgments" / study.revision(model, provider)
        return {p.stem: study.read_json(p) for p in path.glob("*.json")}

    def test_credit_switch_resumes_across_providers_and_preserves_native_results(self):
        self.https.return_value.getresponse.side_effect = [
            response(),
            response(402, error={"code": 402, "message": "Insufficient credits."}),
            response(),
        ]
        self.run_worker("--execute")
        self.assertEqual([call.args[0] for call in self.https.call_args_list],
                         ["openrouter.ai", "openrouter.ai", "api.openai.com"])
        routed = self.native_verdicts("openrouter", "openai/gpt-5.4-mini")
        direct = self.native_verdicts("openai", "gpt-5.4-mini")
        self.assertEqual((len(routed), len(direct)), (1, 1))
        self.assertTrue(routed.keys().isdisjoint(direct))
        for provider, records in (("openrouter", routed), ("openai", direct)):
            self.assertEqual(next(iter(records.values()))["provider"], provider)
        self.run_worker("--execute")
        self.assertEqual(self.https.call_count, 3)
        report_dir = self.output / "reports" / study.revision("gpt-5.4-mini", "openrouter-then-openai")
        report = study.read_json(report_dir / "judge-protocol.json")
        self.assertEqual(report["evaluated"], 2)
        self.assertEqual(report["priced_calls"], 1)
        self.assertEqual({p: data["evaluated"] for p, data in report["providers"].items()},
                         {"openrouter": 1, "openai": 1})

    def test_temporary_credit_reservation_and_rate_limit_stay_on_openrouter(self):
        self.https.return_value.getresponse.side_effect = [
            response(402, error={"code": 402, "metadata": {"limit_source": "openrouter_in_flight_budget"}},
                     retry_after="1"),
            response(429, error={"code": 429, "message": "Too many requests."}, retry_after="1"),
            response(),
        ]
        self.run_worker("--limit", "1", "--execute")
        self.assertEqual([call.args[0] for call in self.https.call_args_list], ["openrouter.ai"] * 3)
        self.assertEqual(len(self.native_verdicts("openrouter", "openai/gpt-5.4-mini")), 1)

    def test_long_and_repeated_explicit_rate_limits_wait_on_openrouter(self):
        rate_limited = {"code": 429, "message": "Too many requests."}
        self.https.return_value.getresponse.side_effect = [
            response(429, error=rate_limited, retry_after="600"),
            *(response(429, error=rate_limited, retry_after="1") for _ in range(4)),
            response(),
        ]
        self.run_worker("--limit", "1", "--execute")
        self.assertEqual([call.args[0] for call in self.https.call_args_list], ["openrouter.ai"] * 6)
        self.assertGreaterEqual(self.sleep.call_args_list[0].args[0], 600)
        self.assertEqual(self.sleep.call_count, 5)
        self.assertEqual(len(self.native_verdicts("openrouter", "openai/gpt-5.4-mini")), 1)
        self.assertFalse(self.native_verdicts("openai", "gpt-5.4-mini"))

    def test_both_exhausted_stop_and_leave_remaining_trials_ungraded(self):
        self.https.return_value.getresponse.side_effect = [
            response(),
            response(402, error={"code": 402, "message": "Insufficient credits."}),
            response(429, error={"code": "insufficient_quota", "type": "insufficient_quota",
                                 "message": "private upstream detail"}),
        ]
        status = self.run_worker("--execute", expected_exit=2)
        self.assertNotIn("private upstream detail", status)
        self.assertEqual([call.args[0] for call in self.https.call_args_list],
                         ["openrouter.ai", "openrouter.ai", "api.openai.com"])
        self.assertEqual(len(self.native_verdicts("openrouter", "openai/gpt-5.4-mini")), 1)
        self.assertFalse(self.native_verdicts("openai", "gpt-5.4-mini"))

    def test_auth_failure_and_ambiguous_timeout_pause_without_changing_provider(self):
        for rejection in (response(401, error={"code": "invalid_api_key", "message": "private upstream detail"}),
                          TimeoutError("private upstream detail")):
            with self.subTest(rejection=type(rejection).__name__):
                self.https.reset_mock()
                self.https.return_value.getresponse.side_effect = [rejection]
                status = self.run_worker("--execute", expected_exit=1)
                self.assertNotIn("private upstream detail", status)
                self.assertEqual([call.args[0] for call in self.https.call_args_list], ["openrouter.ai"])
                self.assertFalse(self.native_verdicts("openrouter", "openai/gpt-5.4-mini"))
                self.assertFalse(self.native_verdicts("openai", "gpt-5.4-mini"))

    def test_combined_continuation_reuses_local_verdicts_and_excludes_infrastructure(self):
        local = self.output
        combined = self.root / "combined"
        shutil.copytree(local, combined)
        rows = study.load_rows(combined)
        for row in rows:
            row["cohort"] = "Mohamad"
        extra = dict(rows[0], cohort="Salman", model="other-agent", run_id=str(UUID(int=3)))
        shutil.copyfile(combined / "packets" / (rows[0]["run_id"] + ".json"),
                        combined / "packets" / (extra["run_id"] + ".json"))
        infra = dict(rows[1], cohort="Salman", model="other-agent", run_id=str(UUID(int=4)),
                     termination="infrastructure_error", outcome="unscored", grade="unscored")
        del infra["packet_sha256"]
        rows.extend([extra, infra])
        study.atomic_json(combined / "rows.json", rows)
        manifest = study.read_json(combined / "study.json")
        manifest.update(trials=4, assigned_trials=4, packets=3, infrastructure_excluded=1,
                        local_study=str(local), rows_sha256=study.file_hash(combined / "rows.json"))
        study.atomic_json(combined / "study.json", manifest)

        self.https.return_value.getresponse.side_effect = [response(), response(), response()]
        self.run_worker("--execute", "--limit", "1")
        self.output = combined
        self.assertIn("1/3 GPT-5.4 mini", self.run_worker())

        folder = runner.result_folders(local)["openrouter"]
        with (folder / "run.lock").open("a") as active:
            fcntl.flock(active, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.assertIn("already holds a run lock", self.run_worker("--execute", expected_exit=1))
        self.assertEqual(self.https.call_count, 1)
        output = self.run_worker("--execute")
        self.assertIn("4 assigned; 1 infrastructure exclusions", output)
        self.assertEqual(len(self.native_verdicts("openrouter", "openai/gpt-5.4-mini")), 3)
        self.run_worker("--execute")
        self.output = local
        self.run_worker("--execute")
        self.assertEqual(len(self.native_verdicts("openrouter", "openai/gpt-5.4-mini")), 2)
        self.assertEqual(self.https.call_count, 3)


if __name__ == "__main__":
    unittest.main()
