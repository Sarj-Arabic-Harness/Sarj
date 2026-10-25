"""Notebook functions; load with exec(..., globals()). No work runs on import."""
from datetime import datetime, timezone
import getpass
import hashlib
import json
import os
import signal
from pathlib import Path
import subprocess
import zipfile


def _full_stamp():
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")


def _full_read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def verify_full_loop_package():
    root = Path(SARJ_FULL_DIR).resolve()
    manifest = _full_read(root / "MANIFEST.json")
    expected = manifest
    actual = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()
              and "__pycache__" not in p.parts and p.suffix != ".pyc"
              and p.name != "MANIFEST.json"}
    if actual != set(expected):
        raise RuntimeError("Package file list changed. Re-upload the original ZIP.")
    for name, digest in expected.items():
        path = root / name
        if not path.resolve().is_relative_to(root) or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise RuntimeError(f"Package hash mismatch: {name}")
    return manifest


def _full_command(label, command, log_path, env):
    print(f"\nRunning: {label}", flush=True)
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    secrets = [env[k] for k in ("HF_TOKEN", "OPENAI_API_KEY", "HUGGING_FACE_HUB_TOKEN") if env.get(k)]
    with log_path.open("w", encoding="utf-8") as log:
        child = subprocess.Popen(command, cwd=SARJ_FULL_DIR, env=env,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True, bufsize=1, start_new_session=True)
        try:
            for line in child.stdout:
                for value in secrets:
                    line = line.replace(value, "[REDACTED]")
                print(line, end="", flush=True)
                log.write(line)
                log.flush()
            return child.wait()
        except BaseException:
            # The new process group contains only this invocation and its task workers.
            try:
                os.killpg(child.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                child.wait()
            raise


def check_full_loop_package():
    """Offline tests, including all ten tasks. No model/API requests."""
    global SARJ_FULL_CHECKS_DIR
    verify_full_loop_package()
    env = _allam_environment()
    SARJ_FULL_CHECKS_DIR = SARJ_ROOT / "setup" / f"full-loop-checks-{_full_stamp()}"
    SARJ_FULL_CHECKS_DIR.mkdir(parents=True, exist_ok=False)
    code = _full_command("all-ten software integration tests", [SARJ_PYTHON, "-u", "-m", "unittest",
                         "discover", "-s", "tests", "-v"], SARJ_FULL_CHECKS_DIR / "tests.log", env)
    (SARJ_FULL_CHECKS_DIR / "summary.json").write_text(json.dumps({
        "software_tests_passed": code == 0, "exit_code": code,
        "model_calls": 0, "interpreter_api_calls": 0,
        "package_manifest_sha256": hashlib.sha256((Path(SARJ_FULL_DIR) / "MANIFEST.json").read_bytes()).hexdigest()
    }, indent=2) + "\n", encoding="utf-8")
    if code:
        raise RuntimeError(f"Software checks failed. Inspect {SARJ_FULL_CHECKS_DIR}")
    print("Software checks passed. No benchmark model score was assigned.", flush=True)


def export_allam_results():
    """Snapshot this batch and its reproducibility records; exclude secrets/caches/weights."""
    global SARJ_ALLAM_RESULTS_ZIP
    if "SARJ_LAST_BATCH_ROOT" not in globals():
        raise RuntimeError("No batch has been created yet.")
    entries = {}
    directories = [("batch", SARJ_LAST_BATCH_ROOT), ("package", SARJ_FULL_DIR)]
    for label, variable in (("software-checks", "SARJ_FULL_CHECKS_DIR"),
                            ("model-setup", "SARJ_ALLAM_SETUP_DIR"),
                            ("server", "SARJ_SERVER_DIR"),
                            ("smoke", "SARJ_ALLAM_SMOKE_DIR")):
        if variable in globals():
            directories.append((label, globals()[variable]))
    for label, directory in directories:
        root = Path(directory)
        for path in sorted(root.rglob("*")):
            if (not path.is_file() or path.is_symlink() or path.suffix == ".pyc"
                    or any(part.startswith(".") or part == "__pycache__" for part in path.relative_to(root).parts)):
                continue
            if path.name.startswith(".env") or path.suffix in {".safetensors", ".bin", ".zip"}:
                continue
            entries[f"{label}/{path.relative_to(root)}"] = path
    SARJ_ALLAM_RESULTS_ZIP = Path(SARJ_ROOT) / f"sarj-allam-combined-results-{_full_stamp()}.zip"
    manifest = {"created_at": datetime.now(timezone.utc).isoformat(),
                "scope": "Current ALLaM batch, setup, raw records and exact source package",
                "human_review": "pending", "files": {}}
    with zipfile.ZipFile(SARJ_ALLAM_RESULTS_ZIP, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, path in entries.items():
            data = path.read_bytes()
            archive.writestr(name, data)
            manifest["files"][name] = hashlib.sha256(data).hexdigest()
        archive.writestr("EXPORT_MANIFEST.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print("Results archive:", SARJ_ALLAM_RESULTS_ZIP, flush=True)
    return SARJ_ALLAM_RESULTS_ZIP


def run_all_ten():
    """One autonomous trial per original task. Save errors as well as successful runs."""
    global SARJ_LAST_BATCH_ROOT
    verify_full_loop_package()
    if "SARJ_FULL_CHECKS_DIR" not in globals():
        raise RuntimeError("Run check_full_loop_package() first.")
    software = _full_read(Path(SARJ_FULL_CHECKS_DIR) / "summary.json")
    manifest_hash = hashlib.sha256((Path(SARJ_FULL_DIR) / "MANIFEST.json").read_bytes()).hexdigest()
    if not software.get("software_tests_passed") or software.get("package_manifest_sha256") != manifest_hash:
        raise RuntimeError("Run check_full_loop_package() on this exact package first.")
    if "SARJ_ALLAM_SMOKE_DIR" not in globals():
        raise RuntimeError("Run the ALLaM smoke cell first.")
    smoke = Path(SARJ_ALLAM_SMOKE_DIR)
    if not _full_read(smoke / "summary.json").get("software_smoke_passed"):
        raise RuntimeError("The ALLaM smoke check did not pass.")
    metadata = _full_read(SARJ_MODEL_CONFIG)
    launch = _full_read(Path(SARJ_SERVER_DIR) / "launch.json")
    if metadata != _full_read(smoke / "model_config.json") or launch != _full_read(smoke / "server_launch.json"):
        raise RuntimeError("The model or server changed since the smoke check.")
    if not _allam_same_process({"pid": launch["pid"], "start_ticks": launch["process_start_ticks"]}):
        raise RuntimeError("The recorded ALLaM server is no longer running.")
    env = _allam_environment()
    env.update({"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"})
    SARJ_LAST_BATCH_ROOT = SARJ_ROOT / "runs" / f"allam-combined-all-ten-{_full_stamp()}"
    SARJ_LAST_BATCH_ROOT.mkdir(parents=True, exist_ok=False)
    command = [SARJ_PYTHON, "-u", "run_batch.py", "--model-config", str(SARJ_MODEL_CONFIG),
               "--server-record", str(Path(SARJ_SERVER_DIR) / "launch.json")]
    try:
        result = _full_command("all-ten offline preflight", command + ["--output-root", str(SARJ_LAST_BATCH_ROOT / "preflight")],
                               SARJ_LAST_BATCH_ROOT / "preflight-console.log", env)
        if result:
            raise RuntimeError("Preflight failed; no live task calls were made.")
        key = env.get("OPENAI_API_KEY", "").strip()
        if not key:
            try:
                from google.colab import userdata
                key = userdata.get("OPENAI_API_KEY").strip()
            except Exception:
                key = getpass.getpass("OpenAI API key for the existing user interpreter (hidden): ").strip()
        if not key:
            raise RuntimeError("The fixed-reply user interpreter needs OPENAI_API_KEY.")
        env["OPENAI_API_KEY"] = key
        print("\nStarting all ten original tasks. One trial each; no automatic retries.", flush=True)
        print("Agent: ALLaM-7B. Existing user interpreter and original task limits are unchanged.", flush=True)
        result = _full_command("ALLaM all-ten batch", command + ["--output-root", str(SARJ_LAST_BATCH_ROOT / "live"), "--run"],
                               SARJ_LAST_BATCH_ROOT / "live-console.log", env)
        print("\nBatch process exit code:", result, flush=True)
        print("Inspect each termination and evaluation. Human semantic/quality review remains pending.", flush=True)
    finally:
        export_allam_results()
    return SARJ_LAST_BATCH_ROOT
