"""Run the matched study in a new directory. Defaults to the two affected Fanar education families."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
from threading import Event

from prepare_serving import digest_args

HERE = Path(__file__).resolve().parent
BUNDLE = HERE.parent / "bundle"
RESEARCH = HERE.parents[2] / "Sarj-Harness/research"
sys.path.insert(0, str(BUNDLE))
import cluster

PYTHON = HERE / ".venv/bin/python"
HARNESS = HERE / ".venv/bin/sarj-harness"
SMOKE = ("SARJ-ES2-MD-5000112-ar", "SARJ-ET6-TA-EI-DIAG-MISC-01-ar")


def config(worker, pack, endpoint):
    cfg = cluster.config(worker, pack)
    cmd = cfg["agent"]["command"]
    cmd[0] = str(HARNESS)
    pos = cmd.index("--endpoint")
    cmd[pos + 1] = endpoint
    if worker["model"] == "fanar":
        pos = cmd.index("--model")
        cmd[pos:pos + 2] = ["--deployment", "fanar"]
    return cfg


def pin_installed_wheel():
    # Compare actual package data and code, including the profile, with the staged wheel.
    import zipfile
    wheel, = HERE.glob("sarj_agent_harness-*.whl")
    root = Path(subprocess.check_output([str(PYTHON), "-I", "-c",
        "import pathlib,sarj_harness;print(pathlib.Path(sarj_harness.__file__).parent.parent)"], text=True).strip())
    with zipfile.ZipFile(wheel) as archive:
        for name in archive.namelist():
            if name.startswith("sarj_harness/") and not name.endswith("/"):
                cluster.check((root / name).read_bytes() == archive.read(name), "Installed wheel mismatch: " + name)
    return cluster.sha(wheel)


def make_plan(population, models):
    chosen = set(cluster.CASES if population == "all" else SMOKE)
    plans = []
    for worker in cluster.STUDY["workers"]:
        ids = [c for c in worker["cases"] if c in chosen]
        if ids and worker["model"] in models:
            plans.append(dict(worker, cases=ids))
    cluster.check(sum(len(w["cases"]) for w in plans) == len(chosen) * len(models), "Selection mismatch")
    return plans


def dispatch_error(record):
    return any(c.get("error_type") == "native_tool_call_returned_as_text"
               for c in record.get("agent", {}).get("inference_calls", []))


def qualify_worker(worker, dest, server_receipt):
    n = worker["gpu"]
    base = f"http://127.0.0.1:{cluster.PORT0 + n}/v1"
    actual = cluster.request_json(base + "/models")
    spec = cluster.read(HERE / "serving/deployments.json")[worker["model"]]
    cluster.check({d["id"] for d in actual["data"]} == {spec["model"]}, "Model identity mismatch")
    attestation = next(p for p in server_receipt["probes"] if p["gpu"] == n)
    cluster.check(attestation["native_call"] and attestation["model"] == spec["model"] and
                  attestation["revision"] == spec["revision"] and
                  attestation.get("serve_args_sha256") == digest_args(spec["serve_args"]), "Wrong serving qualification")
    path = dest / f"gpu-{n}"
    path.mkdir()
    endpoint = base + "/responses"
    if worker["model"] == "fanar":
        # The qualified client and the scored client use the same installed wheel and named profile.
        env = dict(os.environ)
        env.pop("PYTHONPATH", None)
        subprocess.run([str(PYTHON), str(RESEARCH / "check_hermes_dispatch.py"), endpoint,
                        str(path / "automatic-dispatch.json")], check=True, env=env, cwd=HERE)


def run_worker(worker, dest, stopped):
    from runtime.experiments import registry_for, resolve_config, run_experiment, select_tasks
    n = worker["gpu"]
    endpoint = f"http://127.0.0.1:{cluster.PORT0 + n}/v1/responses"
    path = dest / f"gpu-{n}"

    def after_trial(record, evaluation):
        if dispatch_error(record):
            stopped.set()
        return "Native tool text escaped the qualified deployment" if stopped.is_set() else None

    wanted = {cluster.CASES[i]["runner_id"]: cluster.CASES[i] for i in worker["cases"]}
    for pack in sorted({c["pack"] for c in wanted.values()}):
        cluster.check(not stopped.is_set(), "Study stopped after native dispatch error")
        cfg = resolve_config(config(worker, pack, endpoint), cluster.ROOT)
        registry = registry_for(cfg, cluster.ROOT)
        tasks = select_tasks(cfg, registry)
        cluster.check({t["task_id"] for _, t in tasks} == {k for k, c in wanted.items() if c["pack"] == pack},
                      "Unexpected or missing native task")
        for _, task in tasks:
            cluster.check(cluster.digest(task) == wanted[task["task_id"]]["task_sha256"], "Task digest mismatch")
        report = run_experiment(cfg, path / pack, root=cluster.ROOT, registry=registry, resume=False,
                                trial_observer=after_trial)
        cluster.check(not report.get("stop_reason"), report.get("stop_reason"))
        cluster.check(report["trials"] == len(tasks), "Incomplete corrected shard")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", choices=["smoke", "all"], default="smoke")
    parser.add_argument("--models", choices=["fanar", "qwen", "both"], default="fanar")
    parser.add_argument("--run", type=Path, help="New output directory for live inference; omit to inspect the plan")
    parser.add_argument("--qualification", type=Path, help="qualified.json copied from the serving deployment")
    args = parser.parse_args()
    os.environ["SARJ_HARNESS"] = str(HARNESS)
    models = {"fanar", "qwen"} if args.models == "both" else {args.models}
    plans = make_plan(args.population, models)
    cluster.verify_sources()
    wheel = pin_installed_wheel()
    info = {"historical_benchmark_source": cluster.sha(BUNDLE / "source-checksums.json"),
            "wheel_sha256": wheel, "study_sha256": cluster.sha(BUNDLE / "study.json"),
            "deployments_sha256": cluster.sha(BUNDLE / "deployments.json"),
            "corrected_server_deployments_sha256": cluster.sha(HERE / "serving/deployments.json"),
            "probe_sha256": cluster.sha(RESEARCH / "check_hermes_dispatch.py"),
            "population": args.population, "models": sorted(models), "workers": plans}
    if not args.run:
        print(json.dumps({"wheel_sha256": wheel, "cases": sum(len(w["cases"]) for w in plans),
                          "workers": [w["gpu"] for w in plans], "live": False}))
        return
    from scripts.full500 import configure_environment
    configure_environment()
    if not args.qualification or not os.environ.get("OPENAI_API_KEY"):
        parser.error("Live inference needs a serving qualification and the configured simulator credential")
    dest = args.run.resolve()
    if dest.exists() or dest.is_relative_to(cluster.OUT):
        parser.error("Choose a new path outside the interrupted results")
    receipt = cluster.read(args.qualification)
    dest.mkdir(parents=True)
    cluster.write(dest / "server-qualification.json", receipt)
    cluster.write(dest / "condition.json", info)
    stopped = Event()
    with ThreadPoolExecutor(max_workers=len(plans)) as pool:
        list(pool.map(lambda w: qualify_worker(w, dest, receipt), plans))
        list(pool.map(lambda w: run_worker(w, dest, stopped), plans))
    results = cluster.collect(dest)
    cluster.check(results["completed"] == sum(len(w["cases"]) for w in plans), "Receipt count mismatch")
    results.update(planned=results["completed"], complete=True, population=args.population)
    cluster.write(dest / "results.json", results)


if __name__ == "__main__":
    main()
