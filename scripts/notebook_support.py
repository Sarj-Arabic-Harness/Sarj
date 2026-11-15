"""Notebook conveniences around the portable CLI; no alternate task runner."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import queue
import re
import subprocess
import threading
import time
import zipfile


def stamp():
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def no_symlinks(path, root):
    path, root = Path(path), Path(root)
    if not path.is_relative_to(root):
        raise ValueError("Path is outside the selected project")
    if any(p.is_symlink() for p in [path, *path.parents] if p == root or p.is_relative_to(root)):
        raise ValueError("Refusing symlink in project path: " + str(path))


def verify_export(root):
    root = Path(root).resolve()
    manifest = read_json(root / "PORTABLE_EXPORT.json")
    if manifest.get("schema_version") != "sarj-portable-export-v1" or not manifest.get("full_pilot_data_ready"):
        raise RuntimeError("Use the complete prepared 100-task export.")
    for ref, expected in manifest["files"].items():
        relative = PurePosixPath(ref)
        path = root / ref
        no_symlinks(path, root)
        if (relative.is_absolute() or "\\" in ref or any(p in {"", ".", ".."} for p in ref.split("/"))
                or path.is_symlink() or not path.resolve().is_relative_to(root)
                or not path.is_file() or sha(path) != expected):
            raise RuntimeError("Export file missing or changed: " + ref)
    return sha(root / "PORTABLE_EXPORT.json")


def run_logged(command, *, root, label, check=True, progress_file=None, heartbeat_seconds=20):
    """Stream subprocess output in Colab too; persist it even if a command fails."""
    root = Path(root)
    log_path = root / "runs/notebook/logs" / f"{stamp()}-{label}.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"\n{label} — full log: {log_path}", flush=True)
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    # Never let a notebook host's import path select another checkout.
    env.pop("PYTHONPATH", None)
    env.pop("PYTHONHOME", None)
    process = subprocess.Popen([str(p) for p in command], cwd=root, env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               text=True, encoding="utf-8", errors="replace", bufsize=1)
    messages = queue.Queue()

    def reader():
        try:
            for line in process.stdout:
                messages.put(line)
        finally:
            messages.put(None)

    thread = threading.Thread(target=reader, daemon=True)
    thread.start()
    started = time.monotonic()
    try:
        with log_path.open("w", encoding="utf-8") as log:
            while True:
                try:
                    line = messages.get(timeout=heartbeat_seconds)
                except queue.Empty:
                    detail = ""
                    if progress_file and Path(progress_file).is_file():
                        try:
                            progress = read_json(progress_file)
                            detail = f"; completed trials: {progress.get('completed_trials', '?')}"
                        except (ValueError, OSError):
                            pass
                    print(f"{label}: running ({int(time.monotonic() - started)}s{detail})", flush=True)
                    continue
                if line is None:
                    break
                log.write(line)
                log.flush()
                print(line, end="", flush=True)
        code = process.wait()
    except BaseException:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
        raise
    finally:
        process.stdout.close()
        thread.join(timeout=2)
    print(f"{label}: exit {code}. Log saved: {log_path}", flush=True)
    if check and code:
        raise RuntimeError(f"{label} failed (exit {code}). Read the output above or {log_path}. Stop here.")
    return {"returncode": code, "log": str(log_path)}


class NotebookState:
    """Reuse successful offline checks only for identical exported files/evidence."""
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.export_sha = verify_export(self.root)
        self.path = self.root / "runs/notebook/state.json"
        self.data = read_json(self.path) if self.path.is_file() else {}
        if self.data.get("export_sha256") != self.export_sha:
            self.data = {"export_sha256": self.export_sha, "checks": {}}

    def passed(self, name):
        item = self.data.get("checks", {}).get(name, {})
        return bool(item.get("passed") and item.get("evidence") and all(
            (self.root / ref).is_file() and sha(self.root / ref) == expected
            for ref, expected in item["evidence"].items()))

    def mark(self, name, paths):
        evidence = {}
        for path in paths:
            path = Path(path).resolve()
            if not path.is_relative_to(self.root):
                raise ValueError("Evidence must be inside this export")
            evidence[path.relative_to(self.root).as_posix()] = sha(path)
        if not evidence:
            raise ValueError("No check evidence provided")
        self.data["checks"][name] = {"passed": True, "checked_at": stamp(), "evidence": evidence}
        write_json(self.path, self.data)

    def invalidate(self, name):
        self.data["checks"].pop(name, None)
        write_json(self.path, self.data)

    def require_ready(self):
        if verify_export(self.root) != self.export_sha:
            raise RuntimeError("Export changed after validation")
        missing = [name for name in ("readiness", "software", "controls") if not self.passed(name)]
        if missing:
            raise RuntimeError("Complete the offline notebook cells before inference: " + ", ".join(missing))


def validate_software_report(path):
    report = read_json(path)
    if (report.get("successful") is not True or report.get("full_pilot_requested") is not True
            or report.get("failures") or report.get("errors") or report.get("skipped")
            or report.get("paid_model_calls") != 0 or report.get("tests", 0) < 234):
        raise RuntimeError("Full offline software suite did not pass; see " + str(path))
    return report


def validate_control_audit(path):
    report = read_json(path)
    if (report.get("status") != "passed" or report.get("task_count") != 100
            or report.get("finalized_reference_attempts") != 100
            or report.get("automatic_checks_failed") != 0
            or report.get("model_performance_measured") is not False):
        raise RuntimeError("All-100 control audit did not pass; see " + str(path))
    return report


def model_settings(provider, model, user_model, base_url, run_label):
    provider, model, user_model, base_url = (str(x).strip() for x in (provider, model, user_model, base_url))
    if provider not in {"openai", "vllm"} or not model.startswith(provider + "/") or not model.split("/", 1)[1]:
        raise ValueError("Set PROVIDER and MODEL, e.g. openai/<model-id> or vllm/<served-name>.")
    if not user_model.startswith("openai/") or not user_model.split("/", 1)[1]:
        raise ValueError("Set USER_MODEL to the explicit OpenAI interpreter model ID: openai/<model-id>.")
    if provider == "vllm":
        from urllib.parse import urlsplit
        url = urlsplit(base_url)
        if url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password or url.query or url.fragment:
            raise ValueError("Set a reachable vLLM /v1 endpoint without credentials in the URL.")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", run_label):
        raise ValueError("RUN_LABEL must be a simple folder name (letters, digits, dash, underscore).")
    return provider, model, user_model, base_url


def package_results(root, run_output=None):
    """Archive notebook diagnostics and one run, never source caches or credentials."""
    root = Path(root).resolve()
    folders = [root / "runs/notebook"]
    no_symlinks(folders[0], root)
    if run_output and Path(run_output).is_dir():
        no_symlinks(Path(run_output).absolute(), root)
        output = Path(run_output).resolve()
        if not output.is_relative_to(root / "runs") or output == root / "runs":
            raise ValueError("Select one run directory, not the whole project")
        folders.append(output)
    target = root.parent / f"sarj-results-{stamp()}.zip"
    paths = set()
    for folder in folders:
        for path in folder.rglob("*"):
            if path.is_symlink():
                raise ValueError("Refusing symlink in saved results")
            if path.is_file():
                parts = path.relative_to(root).parts
                if any(p.startswith(".env") or p.lower() in {"credentials.json", "secrets.json", "secrets.toml"}
                       for p in parts) or path.suffix in {".pem", ".key"}:
                    raise ValueError("Refusing credential-looking results file: " + str(path))
                paths.add(path)
    with zipfile.ZipFile(target, "x", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(paths):
            archive.write(path, "sarj-results/" + path.relative_to(root).as_posix())
    print("Results archive:", target, flush=True)
    return target
