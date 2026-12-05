"""Check the release manifest and stopped-study guard locally. No model endpoints or GPUs are contacted."""
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from prepare_serving import digest_args
from run_corrected import BUNDLE, HERE, SMOKE, cluster, config, make_plan, pin_installed_wheel, qualify_worker
import os


def main():
    os.environ["SARJ_HARNESS"] = str(HERE / ".venv/bin/sarj-harness")
    cluster.verify_sources()
    name = "corrected_replica_launcher"
    spec = spec_from_file_location(name, HERE / "serving/replicas.py")
    replicas = module_from_spec(spec)
    spec.loader.exec_module(replicas)
    historical = cluster.read(BUNDLE / "deployments.json")
    assert replicas.DEPLOY["qwen"] == historical["qwen"]
    fanar = replicas.DEPLOY["fanar"]["serve_args"]
    assert fanar[:-2] == historical["fanar"]["serve_args"]
    assert fanar[-2] == "--structured-outputs-config" and json.loads(fanar[-1]) == {"backend": "xgrammar", "enable_in_reasoning": True}
    old = cluster.read(HERE.parent / "cluster-results/deployment-qualification.json")
    wk = make_plan("smoke", {"fanar"})
    assert sorted(c for w in wk for c in w["cases"]) == sorted(SMOKE)
    with TemporaryDirectory() as tmp:
        for w in wk:
            g = w["gpu"]
            wanted = replicas.DEPLOY["fanar"]["model"]
            args = replicas.docker_args(w, Path("/cache"), "fixture-uuid")
            pos = args.index("--entrypoint")
            assert args[pos + 1:pos + 3] == ["vllm", replicas.DEPLOY["fanar"]["image"]]
            assert args[pos + 3:] == fanar
            cfg = config(w, "sarj-full500-core-ar", "http://127.0.0.1:1/v1/responses")
            cmd = cfg["agent"]["command"]
            assert cmd[cmd.index("--deployment") + 1] == "fanar" and "--model" not in cmd
            with patch.object(cluster, "request_json", return_value={"data": [{"id": wanted}]}):
                try:
                    qualify_worker(w, Path(tmp), old)
                except ValueError as exc:
                    assert str(exc) == "Wrong serving qualification"
                else:
                    raise AssertionError("Legacy forced probe was admitted")
            def capture(command):
                return "true" if "Running" in str(command) else json.dumps(fanar)
            def request(url, body=None, timeout=10):
                if url.endswith("/models"):
                    return {"data": [{"id": wanted}]}
                return {"output": [{"type": "function_call", "name": "read_receipt", "arguments": '{"id":"ID7"}', "call_id": "id"}]}
            with patch.object(replicas, "capture", side_effect=capture), patch.object(replicas, "request_json", side_effect=request):
                receipt = replicas.await_server(w, "fixture-container")
            assert receipt["gpu"] == g and receipt["serve_args_sha256"] == digest_args(fanar)
    for command in ([str(BUNDLE / "cluster.py"), "run"], [str(BUNDLE / "cluster.py"), "worker", "0"],
                    [str(HERE.parent / "recover_transport.py"), "monitor"]):
        reply = subprocess.run([sys.executable, *command], capture_output=True, text=True)
        assert reply.returncode == 2 and "study was stopped" in reply.stderr
    data = {"wheel_sha256": pin_installed_wheel(), "planned_smoke": len(SMOKE),
            "planned_all": sum(len(w["cases"]) for w in make_plan("all", {"fanar", "qwen"})),
            "legacy_launch_paths_rejected": 3, "corrected_servers_attested_in_fixture": len(wk),
            "historical_forced_only_qualifications_rejected": len(wk), "qwen_serving_unchanged": True,
            "cloud_calls": 0, "real_model_calls": 0}
    (HERE / "launch-check.json").write_text(json.dumps(data, indent=2) + "\n")
    print(data)


if __name__ == "__main__":
    main()
