"""CPU-only Colab orchestration. Importing this module does not run a request."""
from datetime import datetime, timezone
import getpass
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import signal
import stat
import subprocess
import sys
import zipfile


PACKAGE_ROOT_NAME = "sarj-openai-api-v2"
MAX_ZIP_BYTES = 25 * 1024 * 1024
MAX_UNPACKED_BYTES = 80 * 1024 * 1024
MAX_ENTRY_BYTES = 12 * 1024 * 1024
MAX_ENTRIES = 2500


def stamp():
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def safe_name(name):
    """Require a canonical, relative POSIX path; never normalize hostile input."""
    if type(name) is not str or not name or "\\" in name or "\x00" in name:
        raise ValueError("Invalid archive or manifest path")
    parsed = PurePosixPath(name)
    if parsed.is_absolute() or str(parsed) != name or any(p in (".", "..") for p in parsed.parts):
        raise ValueError("Non-canonical archive or manifest path")
    return parsed


def verify_package(package):
    root = Path(package).resolve()
    manifest_path = root / "MANIFEST.json"
    if manifest_path.is_symlink():
        raise ValueError("Manifest must be an ordinary file")
    manifest = read_json(manifest_path)
    if type(manifest) is not dict or not manifest:
        raise ValueError("Package manifest is empty or invalid")
    expected = set()
    for name, digest in manifest.items():
        parsed = safe_name(name)
        if name == "MANIFEST.json" or not re.fullmatch(r"[0-9a-f]{64}", str(digest)):
            raise ValueError("Invalid manifest entry")
        target = root.joinpath(*parsed.parts)
        if (target.is_symlink() or any(p.is_symlink() for p in target.parents if p != root.parent)
                or not target.is_file() or not target.resolve().is_relative_to(root)):
            raise ValueError("Manifest target is not an ordinary package file")
        if sha256(target) != digest:
            raise ValueError("Package file hash mismatch: " + name)
        expected.add(name)
    actual = set()
    for target in root.rglob("*"):
        if target.is_symlink():
            raise ValueError("Unexpected package symlink")
        if target.is_file():
            relative = target.relative_to(root)
            if "__pycache__" in relative.parts or target.suffix == ".pyc":
                continue
            if str(relative) != "MANIFEST.json":
                actual.add(relative.as_posix())
    if actual != expected:
        raise ValueError("Package file list differs from manifest")
    return manifest


def extract_package(archive_bytes, destination, expected_sha256):
    """Safely extract a known release into a new, empty directory."""
    if type(archive_bytes) is not bytes or len(archive_bytes) > MAX_ZIP_BYTES:
        raise ValueError("Uploaded archive exceeds its size limit")
    if not re.fullmatch(r"[0-9a-f]{64}", str(expected_sha256)):
        raise ValueError("Expected archive hash is not configured")
    if hashlib.sha256(archive_bytes).hexdigest() != expected_sha256:
        raise ValueError("Unexpected package version")
    destination = Path(destination)
    if destination.exists():
        raise ValueError("Extraction needs a fresh destination")
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        entries = archive.infolist()
        if len(entries) > MAX_ENTRIES:
            raise ValueError("Too many archive entries")
        names, total = set(), 0
        for item in entries:
            name = item.filename[:-1] if item.is_dir() else item.filename
            parsed = safe_name(name)
            if parsed.parts[0] != PACKAGE_ROOT_NAME:
                raise ValueError("Unexpected package root")
            if name in names:
                raise ValueError("Duplicate archive entry")
            names.add(name)
            mode = stat.S_IFMT(item.external_attr >> 16)
            if mode not in (0, stat.S_IFDIR if item.is_dir() else stat.S_IFREG):
                raise ValueError("Archive contains a non-ordinary file")
            if item.flag_bits & 1 or item.file_size > MAX_ENTRY_BYTES:
                raise ValueError("Encrypted or oversized archive entry")
            total += item.file_size
            if total > MAX_UNPACKED_BYTES:
                raise ValueError("Archive expands beyond its size limit")
        destination.mkdir(parents=True, exist_ok=False)
        for item in entries:
            target = destination.joinpath(*PurePosixPath(item.filename).parts)
            if item.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                data = archive.read(item)
                if len(data) != item.file_size:
                    raise ValueError("Archive length mismatch")
                with target.open("xb") as handle:
                    handle.write(data)
    package = destination / PACKAGE_ROOT_NAME
    verify_package(package)
    return package


def read_api_key():
    """Return a key in memory only. Never put it in a command or output file."""
    key = ""
    try:
        from google.colab import userdata
        value = userdata.get("OPENAI_API_KEY")
        if isinstance(value, str):
            key = value.strip()
    except Exception:
        pass
    if not key:
        key = getpass.getpass("OpenAI API key (hidden; kept in notebook memory only): ").strip()
    if not key or any(c in key for c in "\r\n"):
        raise ValueError("Configure a valid OPENAI_API_KEY in Colab Secrets")
    return key


def child_environment(key=None):
    env = os.environ.copy()
    for name in ("OPENAI_API_KEY", "HF_TOKEN", "HUGGING_FACE_HUB_TOKEN"):
        env.pop(name, None)
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUNBUFFERED="1")
    if key is not None:
        if type(key) is not str or not key.strip():
            raise ValueError("Missing OpenAI API key")
        env["OPENAI_API_KEY"] = key
    return env


def run_logged(label, command, *, cwd, log_path, env):
    print("\nRunning:", label, flush=True)
    target = Path(log_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    secret = env.get("OPENAI_API_KEY", "")
    with target.open("x", encoding="utf-8") as log:
        child = subprocess.Popen(command, cwd=cwd, env=env, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, bufsize=1,
                                 start_new_session=True)
        try:
            for line in child.stdout:
                if secret:
                    line = line.replace(secret, "[REDACTED]")
                print(line, end="", flush=True)
                log.write(line)
                log.flush()
            return child.wait()
        except BaseException:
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
        finally:
            child.stdout.close()


class ColabWorkflow:
    def __init__(self, package, session_root, *, ledger_path, python_path=None):
        self.package = Path(package).resolve()
        self.root = Path(session_root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.setup = self.root / "setup"
        self.setup.mkdir(exist_ok=True)
        self.runs = self.root / "runs"
        self.runs.mkdir(exist_ok=True)
        self.ledger = Path(ledger_path).resolve()
        self.python = str(python_path or self.root / "venv/bin/python")
        self.last_export = None

    def _run(self, label, command, key=None):
        return run_logged(label, command, cwd=self.package,
                          log_path=self.setup / (label + "-" + stamp() + ".log"),
                          env=child_environment(key))

    def prepare(self, *, reuse_environment=False):
        verify_package(self.package)
        if reuse_environment:
            if not Path(self.python).is_file():
                raise RuntimeError("The previous Python environment is missing; no installation was attempted")
            check = ('from importlib.metadata import version; '
                     'assert version("jsonschema") == "4.25.1", "Expected jsonschema 4.25.1"; '
                     'print("Existing environment: jsonschema 4.25.1 verified.")')
            if self._run("check-existing-environment", [self.python, "-u", "-c", check]):
                raise RuntimeError("The previous environment did not pass its dependency check")
        else:
            if not Path(self.python).is_file():
                if self._run("create-environment", [sys.executable, "-m", "venv", "--without-pip", str(Path(self.python).parent.parent)]):
                    raise RuntimeError("Cannot create the CPU environment; inspect setup logs")
            # Colab can omit ensurepip; its pip can target the isolated venv.
            if self._run("install-jsonschema", [sys.executable, "-m", "pip", "--python", self.python,
                                               "install", "--disable-pip-version-check", "jsonschema==4.25.1"]):
                raise RuntimeError("Dependency installation failed; inspect setup logs")
        code = self._run("software-tests", [self.python, "-u", "-m", "unittest", "discover", "-s", "api_tests", "-q"])
        if code:
            raise RuntimeError("Software tests failed; no API calls made")
        code = self._run("offline-preflight", [self.python, "-u", "run_api.py", "preflight", "--output-root", str(self.setup / "preflight")])
        write_json(self.setup / "software-checks.json", {
            "software_tests_passed": True, "preflight_passed": code == 0,
            "manifest_sha256": sha256(self.package / "MANIFEST.json"),
            "paid_api_calls": 0, "gpu_required": False, "reused_environment": reuse_environment,
        })
        if code:
            raise RuntimeError("Preflight failed; no API calls made")
        print("\nCPU setup and software checks passed. No paid API calls made.", flush=True)
        print("Package:", self.package, flush=True)
        print("Records:", self.root, flush=True)

    def audit_previous_response(self, previous_run):
        """Re-parse the saved v1 response offline; never execute its action."""
        self._require_checks()
        previous_run = Path(previous_run).resolve()
        if not previous_run.is_dir():
            print("Previous failed run was not found; offline response replay skipped:", previous_run, flush=True)
            return None
        code = self._run("saved-response-replay", [self.python, "-u", "audit_saved_response.py",
            "--run-dir", str(previous_run), "--output-root", str(self.setup / "phase-replay")])
        if code:
            raise RuntimeError("Saved-response replay did not pass; inspect the offline audit log")
        print("Offline saved-response replay finished. No API call or task action was executed.", flush=True)
        return code

    def _require_checks(self):
        verify_package(self.package)
        checks = read_json(self.setup / "software-checks.json")
        if (checks.get("software_tests_passed") is not True or checks.get("preflight_passed") is not True
                or checks.get("manifest_sha256") != sha256(self.package / "MANIFEST.json")):
            raise RuntimeError("Run software checks on this exact package first")

    def smoke(self, key):
        self._require_checks()
        marker = self.setup / "smoke-started.json"
        if marker.exists():
            raise RuntimeError("Smoke was already attempted in this session; inspect saved results before starting a new session")
        write_json(marker, {"started_at": stamp(), "ledger": str(self.ledger), "automatic_retries": 0})
        code = None
        try:
            code = self._run("api-smoke", [self.python, "-u", "run_api.py", "smoke",
                             "--output-root", str(self.runs / "smoke"), "--budget-ledger", str(self.ledger)], key)
        finally:
            write_json(self.setup / "smoke-checks.json", {"passed": code == 0, "exit_code": code,
                "manifest_sha256": sha256(self.package / "MANIFEST.json")})
            self.export_results()
        if code:
            raise RuntimeError("API smoke did not pass. Inspect the records; the task batch has not started")
        print("\nAPI smoke passed. The ten-task comparison has not started yet.", flush=True)

    def run_models(self, key):
        self._require_checks()
        smoke = read_json(self.setup / "smoke-checks.json")
        if (smoke.get("passed") is not True
                or smoke.get("manifest_sha256") != sha256(self.package / "MANIFEST.json")):
            raise RuntimeError("Run the API smoke cell successfully on this package first")
        marker = self.setup / "batch-started.json"
        if marker.exists():
            raise RuntimeError("This batch was already attempted; no duplicate paid run will start")
        write_json(marker, {"started_at": stamp(), "models": ["gpt-6-luna", "gpt-6.1-sol"],
                            "trials_per_task_per_model": 1, "ledger": str(self.ledger)})
        code = None
        try:
            code = self._run("two-model-batch", [self.python, "-u", "run_api.py", "run",
                             "--output-root", str(self.runs / "batch"), "--budget-ledger", str(self.ledger),
                             "--models", "gpt-6-luna", "gpt-6.1-sol"], key)
            print("\nBatch exit code:", code, flush=True)
            print("Inspect task terminations and pending reviews; a final answer is not a task-success score.", flush=True)
        finally:
            write_json(self.setup / "batch-completion.json", {"exit_code": code, "finished_at": stamp()})
            self.export_results()
        return code

    def export_results(self):
        """Export only explicit evidence roots and manifested source files."""
        entries = {}
        manifest = read_json(self.package / "MANIFEST.json")
        for name in list(manifest) + ["MANIFEST.json"]:
            parsed = safe_name(name)
            path = self.package.joinpath(*parsed.parts)
            if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(self.package):
                raise ValueError("Unsafe package source at export")
            entries["package/" + name] = path
        for label, root in (("runs", self.runs), ("setup", self.setup)):
            for path in sorted(root.rglob("*")):
                relative = path.relative_to(root)
                if (path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root)
                        or any(part.startswith(".") or part in ("__pycache__", "venv") for part in relative.parts)
                        or path.suffix in (".pyc", ".zip", ".safetensors", ".bin")):
                    continue
                entries[label + "/" + relative.as_posix()] = path
        if self.ledger.exists():
            if self.ledger.is_symlink() or not self.ledger.is_file():
                raise ValueError("Unsafe cost ledger at export")
            entries["cost-ledger.json"] = self.ledger
        target = self.root / ("sarj-openai-results-" + stamp() + ".zip")
        index = {"created_at": datetime.now(timezone.utc).isoformat(),
                 "scope": "This Colab session: exact source, smoke, task records, logs and shared cost ledger",
                 "human_review": "pending", "files": {}}
        with zipfile.ZipFile(target, "x", zipfile.ZIP_DEFLATED) as archive:
            for name, path in entries.items():
                data = path.read_bytes()
                archive.writestr(name, data)
                index["files"][name] = hashlib.sha256(data).hexdigest()
            archive.writestr("EXPORT_MANIFEST.json", json.dumps(index, ensure_ascii=False, indent=2) + "\n")
        self.last_export = target
        print("Results archive:", target, flush=True)
        return target
