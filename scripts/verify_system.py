#!/usr/bin/env python3
"""Reproducible full-system verification using the existing Sarj experiment path."""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from runtime.experiments import (
    registry_for,
    resolve_config,
    run_experiment,
    select_tasks,
)
from runtime.packs import read_asset
from runtime.paths import current_benchmark, read_config
from verification.reporting import write_report


DEFAULT_SUITE = current_benchmark()["verification_suite"]


def load_plan(suite=DEFAULT_SUITE, *, root=ROOT, phases=("offline", "model")):
    if suite=='verification/pre_review.suite.json':suite='verification/archive/pre_review-20261026.suite.json'
    definition = json.loads(read_asset(root, suite).read_text())
    if definition.get("schema_version") != "sarj-system-verification-v1":
        raise ValueError("Unsupported verification suite")
    seen_ids, seen_tasks, groups = set(), set(), []
    for group in definition["groups"]:
        if (
            not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", group["id"])
            or group["id"] in seen_ids
            or group["phase"] not in {"offline", "model"}
        ):
            raise ValueError(
                "Verification group identities/phases must be valid and unique"
            )
        seen_ids.add(group["id"])
        if group["phase"] not in phases:
            continue
        config = read_config(group["config"],root)
        discovery = {
            **deepcopy(config),
            "agent": {"type": "reference"},
            "user_simulator": {"mode": "scripted"},
        }
        registry = registry_for(resolve_config(discovery, root), root)
        selected = select_tasks(discovery, registry)
        if len(selected) * config["trials_per_task"] != group["expected_trials"]:
            raise ValueError("Verification selection count changed: " + group["id"])
        for pack, task in selected:
            key = (
                group["population"],
                group.get("expectation"),
                pack.execution_key(task),
            )
            if key in seen_tasks:
                raise ValueError(
                    "Verification suite double-counts a task version: "
                    + task["task_id"]
                )
            seen_tasks.add(key)
        groups.append({**group, "task_ids": [task["task_id"] for _, task in selected]})
    if not groups:
        raise ValueError("No verification groups selected")
    return {
        "schema_version": "sarj-system-verification-plan-v1",
        "suite": suite,
        "groups": groups,
        "expected_trials": sum(group["expected_trials"] for group in groups),
    }


def configure_model(config, model, base_url, user_model, user_base_url):
    config = deepcopy(config)
    if config["agent"]["type"] == "inspect":
        if not model:
            raise ValueError("An explicit evaluated model is required")
        config["agent"]["model"] = model
        if base_url:
            config["agent"]["base_url"] = base_url
    if config.get("user_simulator", {}).get("mode") != "scripted":
        if not user_model:
            raise ValueError(
                "An explicit, separate simulator model configuration is required"
            )
        config["user_simulator"]["model"] = user_model
        if user_base_url:
            config["user_simulator"]["base_url"] = user_base_url
    return config


class LocalMLX:
    def __init__(self, python, weights, output):
        self.python, self.weights, self.output = (
            Path(python).absolute(),
            Path(weights).resolve(strict=True),
            Path(output),
        )
        # A virtualenv's python is commonly a symlink. Dereferencing it bypasses
        # pyvenv.cfg and silently selects the base interpreter's site-packages.
        if not self.python.is_file() or not os.access(self.python, os.X_OK):
            raise ValueError("Local MLX Python must be an existing executable")
        if not (self.weights / "config.json").is_file():
            raise ValueError(
                "Local weights must be a complete, previously downloaded model"
            )
        self.process = None

    def __enter__(self):
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            self.port = listener.getsockname()[1]
        self.log = (self.output / "local-model-server.log").open("x")
        command = [
            str(self.python),
            str(ROOT / "scripts/serve_mlx_local.py"),
            "--model",
            str(self.weights),
            "--host",
            "127.0.0.1",
            "--port",
            str(self.port),
            "--temp",
            "0",
            "--max-tokens",
            "4000",
        ]
        try:
            self.process = subprocess.Popen(
                command,
                cwd=ROOT,
                stdout=self.log,
                stderr=subprocess.STDOUT,
                env={**os.environ, "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"},
            )
            deadline = time.monotonic() + 60
            while True:
                if self.process.poll() is not None:
                    raise RuntimeError("Local model server exited; inspect its log")
                try:
                    with urllib.request.urlopen(
                        self.base_url + "/models", timeout=1
                    ) as response:
                        if response.status == 200:
                            break
                except (OSError, TimeoutError):
                    pass
                if time.monotonic() >= deadline:
                    raise TimeoutError("Local model server readiness budget exhausted")
                time.sleep(0.5)
        except BaseException:
            self.close()
            raise
        return self

    @property
    def model(self):
        return "vllm/" + str(self.weights)

    @property
    def base_url(self):
        return f"http://127.0.0.1:{self.port}/v1"

    def close(self):
        if self.process is not None and self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=5)
        self.log.close()
        (self.output / "server-cleanup.json").write_text(
            json.dumps(
                {
                    "pid": self.process.pid if self.process else None,
                    "stopped": self.process is None or self.process.poll() is not None,
                }
            )
            + "\n"
        )

    def __exit__(self, *args):
        self.close()


def execute(
    plan,
    output,
    *,
    model=None,
    base_url=None,
    user_model=None,
    user_base_url=None,
    report_path=None,
):
    output = Path(output)
    for group in plan["groups"]:
        folder = output / "trials" / group["id"]
        config = read_config(group["config"])
        if group["phase"] == "model":
            config = configure_model(config, model, base_url, user_model, user_base_url)
        print(
            json.dumps(
                {
                    "event": "group_started",
                    "group": group["id"],
                    "expected": group["expected_trials"],
                }
            ),
            flush=True,
        )
        summary = run_experiment(config, folder)
        report = write_report(output, report_path)
        print(
            json.dumps(
                {
                    "event": "group_completed",
                    "group": group["id"],
                    "completed": summary["trials"],
                    "strict_passed": summary["strict_passed"],
                    "pending_review": summary["pending_review"],
                    "infrastructure_attempts": summary["infrastructure_attempts"],
                    "overall_completed": report["completed_trials"],
                }
            ),
            flush=True,
        )
        if group["phase"] == "offline":
            bad = (
                summary["infrastructure_attempts"]
                or summary["unscored"]
                or summary["trials"] != group["expected_trials"]
            )
            if group["expectation"] == "required_failure":
                bad = (
                    bad
                    or summary["strict_scored"] != summary["trials"]
                    or summary["strict_passed"] != 0
                )
            else:
                bad = bad or summary["strict_scored"] != summary["strict_passed"]
            if bad:
                raise RuntimeError("An engineering control failed: " + group["id"])
    return write_report(output, report_path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["plan", "run", "report"])
    parser.add_argument("--suite", default=DEFAULT_SUITE)
    parser.add_argument("--phase", choices=["all", "offline", "model"], default="all")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--model")
    parser.add_argument("--base-url")
    parser.add_argument("--user-model")
    parser.add_argument("--user-base-url")
    parser.add_argument("--local-mlx", action="store_true")
    parser.add_argument("--weights", type=Path)
    parser.add_argument("--mlx-python", type=Path)
    parser.add_argument(
        "--local-user-model",
        action="store_true",
        help="Explicitly use the local model in the separate interpreter role too",
    )
    args = parser.parse_args(argv)
    if args.command == "report":
        if not args.output:
            parser.error("--output is required")
        result = write_report(args.output, args.report)
        print(
            json.dumps(
                {
                    key: value
                    for key, value in result.items()
                    if key not in {"trials", "groups"}
                },
                indent=2,
            )
        )
        return 0
    phases = ("offline", "model") if args.phase == "all" else (args.phase,)
    plan = load_plan(args.suite, phases=phases)
    if args.command == "plan":
        print(json.dumps(plan, indent=2))
        return 0
    if not args.output:
        parser.error("--output is required")
    if "model" in phases:
        candidate = args.model
        user_candidate = args.user_model
        candidate_url = args.base_url
        user_url = args.user_base_url
        if args.local_mlx:
            if not args.weights or not args.mlx_python:
                parser.error("--weights and --mlx-python are required with --local-mlx")
            if args.local_user_model and args.user_model:
                parser.error("Choose --user-model or --local-user-model")
            preview = LocalMLX(args.mlx_python, args.weights, args.output)
            candidate = "vllm/" + str(preview.weights)
            candidate_url = "http://127.0.0.1:1/v1"
            if args.local_user_model:
                user_candidate, user_url = candidate, candidate_url
        for group in plan["groups"]:
            if group["phase"] == "model":
                config = read_config(group["config"])
                resolve_config(
                    configure_model(
                        config, candidate, candidate_url, user_candidate, user_url
                    )
                )
    args.output.mkdir(parents=True, exist_ok=True)
    marker = args.output / "plan.json"
    if marker.exists():
        raise ValueError(
            "Verification output already contains a plan; existing receipts will not be overwritten"
        )
    plan.update(
        created_at=datetime.now(timezone.utc).isoformat(),
        model=args.model,
        user_model=args.user_model,
        local_mlx=args.local_mlx,
        local_user_model=args.local_user_model,
    )
    marker.write_text(json.dumps(plan, indent=2) + "\n")
    write_report(args.output, args.report)
    if "offline" in phases:
        with (args.output / "software-tests.log").open("x") as log:
            subprocess.run(
                [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
                cwd=ROOT,
                stdout=log,
                stderr=subprocess.STDOUT,
                check=True,
            )
    try:
        if args.local_mlx:
            if not args.weights or not args.mlx_python:
                parser.error("--weights and --mlx-python are required with --local-mlx")
            with LocalMLX(args.mlx_python, args.weights, args.output) as server:
                if args.local_user_model and args.user_model:
                    raise ValueError(
                        "Choose explicit --user-model or --local-user-model"
                    )
                metadata = {
                    "model": server.model,
                    "endpoint": server.base_url,
                    "weights": str(server.weights),
                    "model_config_sha256": hashlib.sha256(
                        (server.weights / "config.json").read_bytes()
                    ).hexdigest(),
                    "simulator_model": (
                        server.model if args.local_user_model else args.user_model
                    ),
                    "generation": {"max_tokens": 4000, "temperature": 0},
                    "model_server_pid": server.process.pid,
                }
                (args.output / "model.json").write_text(
                    json.dumps(metadata, indent=2) + "\n"
                )
                execute(
                    plan,
                    args.output,
                    model=server.model,
                    base_url=server.base_url,
                    user_model=(
                        server.model if args.local_user_model else args.user_model
                    ),
                    user_base_url=(
                        server.base_url if args.local_user_model else args.user_base_url
                    ),
                    report_path=args.report,
                )
        else:
            execute(
                plan,
                args.output,
                model=args.model,
                base_url=args.base_url,
                user_model=args.user_model,
                user_base_url=args.user_base_url,
                report_path=args.report,
            )
    finally:
        write_report(args.output, args.report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
