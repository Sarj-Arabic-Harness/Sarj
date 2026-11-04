"""Colab helpers: stop recorded Qwen/ALLaM servers, pin ALLaM, start and smoke-test.

Load this file with exec(..., globals()), then call prepare_allam(),
start_allam(), and smoke_allam() in separate cells. No work runs on import.
The existing /content/sarj-staged/venv is reused; no packages are installed.
"""
import hashlib
import json
import os
from pathlib import Path
import queue
import signal
import socket
import subprocess
import threading
import time
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


ALLAM_MODEL = "humain-ai/ALLaM-7B-Instruct-preview"
ALLAM_REVISION = "a28dd1e67420cde72d3629c8633a974cf7d9c366"
ALLAM_SERVED = "sarj-allam-7b"
ALLAM_CONTEXT = 4096
ALLAM_TEMPLATE_KWARGS = {}


def _allam_check_configuration(metadata):
    """Reject stale Qwen settings and any unrequested ALLaM revision or context."""
    expected = {"model_id": ALLAM_MODEL, "revision": ALLAM_REVISION,
                "served_model_name": ALLAM_SERVED, "context_length": ALLAM_CONTEXT,
                "chat_template_kwargs": ALLAM_TEMPLATE_KWARGS}
    if any(metadata.get(key) != value for key, value in expected.items()):
        raise RuntimeError("Use the pinned ALLaM 7B configuration with its native 4096-token context.")


def _allam_stamp():
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")


def _allam_write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                    encoding="utf-8")


def _allam_read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _allam_environment():
    global SARJ_ROOT, SARJ_PYTHON, SARJ_HF_ENV
    SARJ_ROOT = Path(globals().get("SARJ_ROOT", "/content/sarj-staged"))
    SARJ_PYTHON = str(globals().get("SARJ_PYTHON", SARJ_ROOT / "venv/bin/python"))
    if not Path(SARJ_PYTHON).is_file():
        raise RuntimeError("The existing Sarj venv is missing; restore the earlier installation first.")
    env = dict(os.environ)
    env.update(globals().get("SARJ_HF_ENV", {}))
    if not env.get("HF_TOKEN"):
        try:
            from google.colab import userdata
            token = userdata.get("HF_TOKEN")
        except Exception:
            token = None
        if token:
            env["HF_TOKEN"] = token
    # Only this restricted map is retained for subsequent notebook subprocesses.
    SARJ_HF_ENV = {key: value for key, value in env.items()
                   if key in {"HF_TOKEN", "HF_HOME", "HF_HUB_CACHE", "TRANSFORMERS_CACHE"}}
    env.update({"TOKENIZERS_PARALLELISM": "false", "VLLM_NO_USAGE_STATS": "1",
                "DO_NOT_TRACK": "1", "HF_HUB_DISABLE_TELEMETRY": "1"})
    env.pop("VLLM_ATTENTION_BACKEND", None)
    env.pop("VLLM_USE_V1", None)
    return env


def _allam_proc(pid):
    """Read Linux identity; start_ticks protects against PID reuse."""
    try:
        raw = Path(f"/proc/{pid}/stat").read_text()
        fields = raw[raw.rfind(")") + 2:].split()
        if fields[0] == "Z":
            return None
        command = [part.decode(errors="replace") for part in
                   Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0") if part]
        boot = next(int(line.split()[1]) for line in Path("/proc/stat").read_text().splitlines()
                    if line.startswith("btime "))
        ticks = int(fields[19])
        return {"pid": int(pid), "ppid": int(fields[1]), "start_ticks": ticks,
                "create_time": boot + ticks / os.sysconf("SC_CLK_TCK"), "command": command}
    except (FileNotFoundError, ProcessLookupError):
        return None


def _allam_descendants(parent):
    processes = []
    for entry in Path("/proc").iterdir():
        if entry.name.isdigit():
            try:
                item = _allam_proc(int(entry.name))
            except (PermissionError, ValueError, StopIteration):
                continue
            if item:
                processes.append(item)
    owned = {parent["pid"]: parent}
    while True:
        added = [item for item in processes if item["ppid"] in owned and item["pid"] not in owned]
        if not added:
            return list(owned.values())
        owned.update({item["pid"]: item for item in added})


def _allam_same_process(saved):
    actual = _allam_proc(saved["pid"])
    return actual is not None and actual["start_ticks"] == saved["start_ticks"]


def _allam_stop_owned(owned, wait_seconds=20):
    """Signal only the captured identities, protecting every operation from PID reuse."""
    result = {"owned_processes": owned, "signals": []}
    for item in owned:
        if _allam_same_process(item):
            try:
                os.kill(item["pid"], signal.SIGTERM)
                result["signals"].append({"pid": item["pid"], "signal": "SIGTERM"})
            except ProcessLookupError:
                pass
    deadline = time.monotonic() + wait_seconds
    while time.monotonic() < deadline and any(_allam_same_process(p) for p in owned):
        time.sleep(0.5)
    for item in owned:
        if _allam_same_process(item):
            try:
                os.kill(item["pid"], signal.SIGKILL)
                result["signals"].append({"pid": item["pid"], "signal": "SIGKILL"})
            except ProcessLookupError:
                pass
    result["still_running"] = [item["pid"] for item in owned if _allam_same_process(item)]
    return result


def _allam_port_open():
    with socket.socket() as probe:
        probe.settimeout(0.3)
        return probe.connect_ex(("127.0.0.1", 8000)) == 0


def _allam_gpu():
    text = subprocess.check_output([
        "nvidia-smi", "--query-gpu=name,memory.total,memory.used,memory.free,driver_version",
        "--format=csv,noheader,nounits"], text=True).strip()
    rows = [row.split(", ") for row in text.splitlines()]
    if len(rows) != 1 or len(rows[0]) != 5:
        raise RuntimeError("This setup requires exactly one visible GPU.")
    name, total, used, free, driver = rows[0]
    apps = subprocess.check_output([
        "nvidia-smi", "--query-compute-apps=pid,process_name,used_memory",
        "--format=csv,noheader,nounits"], text=True).strip()
    return {"name": name, "total_mib": int(total), "used_mib": int(used),
            "free_mib": int(free), "driver_version": driver, "compute_processes": apps}


def _allam_idle_gpu():
    info = _allam_gpu()
    if "A100" not in info["name"] or info["total_mib"] < 38000:
        raise RuntimeError("Use the A100 40GB runtime for this unquantized ALLaM setup.")
    if info["compute_processes"] or info["used_mib"] > 1500:
        raise RuntimeError("GPU memory is still occupied. No unrelated process was stopped. "
                           "Inspect nvidia-smi before continuing.")
    if _allam_port_open():
        raise RuntimeError("Port 8000 is occupied; refusing to replace an unverified server.")
    return info


def _allam_stop_recorded_servers(root):
    """Stop only verified Qwen/ALLaM server processes recorded by our earlier setup."""
    paths = list((root / "servers").glob("*/launch.json"))
    old_dir = globals().get("SARJ_SERVER_DIR")
    if old_dir:
        paths.insert(0, Path(old_dir) / "launch.json")
    audit = {"timestamp_utc": _allam_stamp(), "before": _allam_gpu(), "servers": []}
    seen = set()
    for path in paths:
        if not path.is_file():
            continue
        try:
            record = _allam_read(path)
        except (ValueError, OSError):
            continue
        if not isinstance(record, dict):
            continue
        command = record.get("command", [])
        if (not isinstance(command, list) or not all(isinstance(s, str) for s in command)
                or command.count("--model") != 1 or command.index("--model") + 1 >= len(command)
                or command[command.index("--model") + 1] not in {
                    "Qwen/Qwen3-8B", "humain-ai/ALLaM-7B-Instruct-preview"}):
            continue
        pid = record.get("pid")
        if type(pid) is not int or pid in seen:
            continue
        current = _allam_proc(pid)
        if current is None:
            continue
        # No broad process-name matching, pkill, killall, or guessed PID.
        if current["command"] != command:
            continue
        saved_ticks = record.get("process_start_ticks")
        if saved_ticks is not None and current["start_ticks"] != saved_ticks:
            continue
        try:
            launched = datetime.strptime(record["timestamp_utc"], "%Y%m%dT%H%M%S.%fZ").replace(
                tzinfo=timezone.utc).timestamp()
        except (KeyError, TypeError, ValueError):
            continue
        if not launched - 10 <= current["create_time"] <= launched + 300:
            continue
        seen.add(pid)
        owned = _allam_descendants(current)
        info = {"source_launch": str(path), "verified_root": current,
                **_allam_stop_owned(owned)}
        audit["servers"].append(info)
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        gpu = _allam_gpu()
        if not _allam_port_open() and not gpu["compute_processes"] and gpu["used_mib"] <= 1500:
            break
        time.sleep(1)
    audit["after"] = _allam_idle_gpu()
    audit["port_8000_closed"] = True
    audit["gpu_released"] = True
    return audit


def _allam_subprocess(code, arguments, env, log):
    process = subprocess.Popen([SARJ_PYTHON, "-u", "-c", code, *map(str, arguments)],
                               env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               text=True, bufsize=1)
    output = queue.Queue()

    def read_lines():
        try:
            for line in process.stdout:
                output.put(line)
        finally:
            output.put(None)

    reader = threading.Thread(target=read_lines, daemon=True)
    reader.start()
    started = time.monotonic()
    try:
        with Path(log).open("w", encoding="utf-8") as target:
            while True:
                try:
                    line = output.get(timeout=15)
                except queue.Empty:
                    print(f"Preparing ALLaM snapshot: {time.monotonic() - started:.0f}s elapsed...", flush=True)
                    continue
                if line is None:
                    break
                # Redact complete lines before either persistence or display.
                for key in ("HF_TOKEN", "HUGGING_FACE_HUB_TOKEN"):
                    if env.get(key):
                        line = line.replace(env[key], "[REDACTED]")
                target.write(line)
                target.flush()
                print(line, end="", flush=True)
        returncode = process.wait()
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        process.stdout.close()
        reader.join(timeout=1)
    if returncode:
        raise RuntimeError(f"Setup stopped. Inspect {log}")


def prepare_allam():
    """Cell 1: verified previous-server shutdown, immutable ALLaM snapshot and native template."""
    global SARJ_ALLAM_SETUP_DIR, SARJ_MODEL_CONFIG
    env = _allam_environment()
    SARJ_ALLAM_SETUP_DIR = SARJ_ROOT / "setup" / f"allam-{_allam_stamp()}"
    SARJ_ALLAM_SETUP_DIR.mkdir(parents=True, exist_ok=False)
    print("Stopping only recorded Qwen/ALLaM servers and checking GPU release...", flush=True)
    stopped = _allam_stop_recorded_servers(SARJ_ROOT)
    _allam_write(SARJ_ALLAM_SETUP_DIR / "previous_server_stop.json", stopped)
    print("Confirmed: previous server stopped or already absent; port 8000 is closed and GPU is released.", flush=True)
    print("Free GPU memory:", stopped["after"]["free_mib"], "MiB", flush=True)
    SARJ_MODEL_CONFIG = SARJ_ALLAM_SETUP_DIR / "model_config.json"
    probe = r'''
import hashlib, json, re, shutil, sys
from pathlib import Path
from importlib.metadata import version
from huggingface_hub import HfApi, hf_hub_download, snapshot_download, try_to_load_from_cache
from transformers import AutoTokenizer
import torch

destination = Path(sys.argv[1])
versions = {p: version(p) for p in ("torch", "vllm", "transformers", "huggingface_hub", "xgrammar")}
assert versions["vllm"] == "0.11.0", "Use the already validated vLLM 0.11.0 environment."
assert versions["torch"].startswith("2.8.0") and torch.version.cuda == "12.8"
model_id = "humain-ai/ALLaM-7B-Instruct-preview"
revision = "a28dd1e67420cde72d3629c8633a974cf7d9c366"
info = HfApi().model_info(model_id, revision=revision, files_metadata=True)
assert info.sha == revision, "Hub returned a different model revision."
assert isinstance(revision, str) and re.fullmatch(r"[0-9a-f]{40}", revision)
config_path = Path(hf_hub_download(model_id, "config.json", revision=revision))
config = json.loads(config_path.read_text())
assert config.get("model_type") == "llama" and config.get("max_position_embeddings", 0) >= 4096
assert not config.get("quantization_config"), "Expected original unquantized model"
weights = [f for f in info.siblings if f.rfilename.endswith(".safetensors")]
assert weights and all(type(f.size) is int and f.size > 0 for f in weights)
weight_bytes = sum(f.size for f in weights)
cached_weight_bytes = 0
for weight in weights:
    cached = try_to_load_from_cache(model_id, weight.rfilename, revision=revision)
    if isinstance(cached, str) and Path(cached).is_file() and Path(cached).stat().st_size == weight.size:
        cached_weight_bytes += weight.size
missing_weight_bytes = weight_bytes - cached_weight_bytes
free_bytes = shutil.disk_usage("/content").free
assert free_bytes > missing_weight_bytes + 3 * 1024**3, "Insufficient disk for missing weights; preserve earlier runs before making space."
print("Pinned model:", model_id, revision, flush=True)
print(f"Original BF16 weights: {weight_bytes / 1024**3:.1f} GiB; already cached: {cached_weight_bytes / 1024**3:.1f} GiB", flush=True)
print(f"Missing weights to download: {missing_weight_bytes / 1024**3:.1f} GiB", flush=True)
snapshot = Path(snapshot_download(model_id, revision=revision, max_workers=2,
    allow_patterns=["*.json", "*.safetensors", "*.model", "*.txt", "*.jinja", "*.tiktoken"]))
tokenizer = AutoTokenizer.from_pretrained(model_id, revision=revision,
    trust_remote_code=False, local_files_only=True)
assert isinstance(tokenizer.chat_template, str) and tokenizer.chat_template
messages = [{"role": "system", "content": "أنت مساعد خدمة عملاء. أجب باختصار باللغة العربية."},
            {"role": "user", "content": "ما دور مساعد خدمة العملاء؟"}]
kwargs = {}
rendered = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, **kwargs)
ids = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, **kwargs)
assert all(m["content"] in rendered for m in messages)
assert ids == tokenizer.encode(rendered, add_special_tokens=False)
files = {}
for filename in ("config.json", "tokenizer_config.json", "tokenizer.json", "generation_config.json"):
    path = snapshot / filename
    if path.is_file():
        files[filename] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}
report = {"model_id": model_id, "revision": revision, "architectures": config.get("architectures"),
    "context_length": 4096, "native_context_length": config["max_position_embeddings"],
    "served_model_name": "sarj-allam-7b", "chat_template": tokenizer.chat_template,
    "chat_template_sha256": hashlib.sha256(tokenizer.chat_template.encode()).hexdigest(),
    "chat_template_kwargs": kwargs, "snapshot_path": str(snapshot), "source_files": files,
    "weight_files": [{"path": f.rfilename, "bytes": f.size} for f in weights],
    "weight_bytes": weight_bytes, "cached_weight_bytes": cached_weight_bytes,
    "missing_weight_bytes": missing_weight_bytes, "free_disk_bytes_before_download": free_bytes,
    "probe": {"messages": messages, "rendered_prompt": rendered, "token_ids": ids, "input_tokens": len(ids)},
    "planned_inference": {"dtype": "bfloat16", "quantization": None},
    "sampling": {"temperature": 0.7, "top_p": 0.8, "top_k": 20, "seed": 0},
    "versions": versions, "python_version": sys.version, "torch_cuda_version": torch.version.cuda,
    "raw_model_config": config, "status": "configuration_and_tokenizer_verified"}
destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Snapshot downloaded; native tokenizer and chat template verified.", flush=True)
print("Prompt tokens:", len(ids)); print("Versions:", report["versions"])
print("Configuration:", destination)
'''
    _allam_subprocess(probe, [SARJ_MODEL_CONFIG], env, SARJ_ALLAM_SETUP_DIR / "download.log")
    print("Ready for start_allam(). Earlier Qwen and ALLaM files are preserved.", flush=True)
    return SARJ_MODEL_CONFIG


class _ALLaMNoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _allam_http(path, output, payload=None, timeout=10):
    """Persist exact local request and response before interpreting the body."""
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    url = "http://127.0.0.1:8000" + path
    body = None if payload is None else json.dumps(payload, ensure_ascii=False, allow_nan=False).encode()
    if body is not None:
        (output / "request.json").write_bytes(body)
    _allam_write(output / "request_metadata.json", {"url": url, "method": "GET" if body is None else "POST",
                "headers": {"Content-Type": "application/json"}, "automatic_retries": 0,
                "timeout_seconds": timeout})
    opener = build_opener(ProxyHandler({}), _ALLaMNoRedirects())
    request = Request(url, data=body, headers={"Content-Type": "application/json"})
    started = time.monotonic()
    try:
        try:
            response = opener.open(request, timeout=timeout)
        except HTTPError as error:
            response = error
        with response:
            raw = response.read()
            (output / "response.raw.json").write_bytes(raw)
            _allam_write(output / "http_response.json", {"status": response.code,
                        "headers": dict(response.headers), "request_wall_seconds": time.monotonic() - started})
            if response.code != 200:
                raise RuntimeError(f"Local server returned HTTP {response.code}; inspect {output}")
        return json.loads(raw)
    except Exception as error:
        _allam_write(output / "error.json", {"type": type(error).__name__, "message": str(error)})
        raise


def start_allam():
    """Cell 2: launch one verified BF16 ALLaM server on the released GPU."""
    global SARJ_SERVER_DIR, SARJ_ALLAM_PROCESS
    env = _allam_environment()
    if "SARJ_MODEL_CONFIG" not in globals():
        raise RuntimeError("Run prepare_allam() first.")
    metadata = _allam_read(SARJ_MODEL_CONFIG)
    _allam_check_configuration(metadata)
    before = _allam_idle_gpu()
    SARJ_SERVER_DIR = SARJ_ROOT / "servers" / f"allam-{_allam_stamp()}"
    SARJ_SERVER_DIR.mkdir(parents=True, exist_ok=False)
    command = [SARJ_PYTHON, "-u", "-m", "vllm.entrypoints.openai.api_server",
        "--model", ALLAM_MODEL, "--revision", metadata["revision"],
        "--tokenizer-revision", metadata["revision"], "--served-model-name", ALLAM_SERVED,
        "--host", "127.0.0.1", "--port", "8000", "--dtype", "bfloat16",
        "--max-model-len", str(ALLAM_CONTEXT), "--max-num-seqs", "1",
        "--max-num-batched-tokens", "4096", "--gpu-memory-utilization", "0.85",
        "--generation-config", "vllm", "--enforce-eager", "--seed", "0"]
    env.update({"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"})
    log_path = SARJ_SERVER_DIR / "server.log"
    launch = {"timestamp_utc": _allam_stamp(), "model_config_file": str(SARJ_MODEL_CONFIG),
              "command": command, "status": "starting", "base_url": "http://127.0.0.1:8000",
              "log_file": str(log_path), "gpu_before": before,
              "chat_template_kwargs": ALLAM_TEMPLATE_KWARGS,
              "environment_overrides": {"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"},
              "versions": metadata["versions"]}
    _allam_write(SARJ_SERVER_DIR / "launch.json", launch)
    print("Starting ALLaM-7B BF16, one sequence, 4,096-token context...", flush=True)
    started = time.monotonic()
    next_notice = 0
    owned = {}
    identity = None
    try:
        with log_path.open("w", encoding="utf-8") as log:
            SARJ_ALLAM_PROCESS = subprocess.Popen(command, env=env, stdout=log, stderr=subprocess.STDOUT,
                                                 start_new_session=True)
        launch["pid"] = SARJ_ALLAM_PROCESS.pid
        _allam_write(SARJ_SERVER_DIR / "launch.json", launch)
        identity = _allam_proc(SARJ_ALLAM_PROCESS.pid)
        if identity is None:
            raise RuntimeError("ALLaM server exited before its process identity was recorded; inspect server.log.")
        if identity["command"] != command:
            raise RuntimeError("New ALLaM process identity did not match its requested command.")
        owned[identity["pid"]] = identity
        launch.update({"process_start_ticks": identity["start_ticks"],
                       "process_create_time": identity["create_time"], "process_group_id": os.getpgid(identity["pid"])})
        _allam_write(SARJ_SERVER_DIR / "launch.json", launch)
        while time.monotonic() - started < 600:
            if _allam_same_process(identity):
                owned.update({p["pid"]: p for p in _allam_descendants(identity)})
            if SARJ_ALLAM_PROCESS.poll() is not None:
                raise RuntimeError("ALLaM server exited; inspect server.log.")
            elapsed = time.monotonic() - started
            if elapsed >= next_notice:
                print(f"Loading: {elapsed:.0f}s; log: {log_path}", flush=True)
                next_notice += 30
            if _allam_port_open():
                try:
                    reported = _allam_http("/v1/models", SARJ_SERVER_DIR / "readiness" / _allam_stamp())
                except Exception:
                    time.sleep(2)
                    continue
                matches = [m for m in reported.get("data", []) if m.get("id") == ALLAM_SERVED]
                if len(matches) != 1 or matches[0].get("max_model_len") != ALLAM_CONTEXT:
                    raise RuntimeError("The local endpoint reports a different model/context.")
                launch.update({"status": "ready", "reported_model": matches[0],
                               "startup_seconds": round(elapsed, 2), "gpu_after": _allam_gpu(),
                               "owned_processes": list(owned.values())})
                _allam_write(SARJ_SERVER_DIR / "launch.json", launch)
                print("ALLaM server ready. Launch record:", SARJ_SERVER_DIR / "launch.json", flush=True)
                return SARJ_SERVER_DIR
            time.sleep(2)
        raise TimeoutError("ALLaM server startup exceeded 600 seconds; inspect server.log.")
    except BaseException as error:
        launch.update({"status": "startup_failed", "error": {"type": type(error).__name__, "message": str(error)}})
        try:
            if identity is not None and _allam_same_process(identity):
                owned.update({p["pid"]: p for p in _allam_descendants(identity)})
            launch["failure_cleanup"] = _allam_stop_owned(list(owned.values()))
            launch["failure_cleanup"]["port_8000_open_after_cleanup"] = _allam_port_open()
            launch["failure_cleanup"]["gpu_after_cleanup"] = _allam_gpu()
        except Exception as cleanup_error:
            launch["failure_cleanup_error"] = {"type": type(cleanup_error).__name__, "message": str(cleanup_error)}
        _allam_write(SARJ_SERVER_DIR / "launch.json", launch)
        if log_path.is_file():
            print(log_path.read_text(encoding="utf-8")[-10000:], flush=True)
        raise


def smoke_allam():
    """Cell 3: one unconstrained Arabic call; compare exact local/server tokens."""
    global SARJ_ALLAM_SMOKE_DIR
    if "SARJ_SERVER_DIR" not in globals() or "SARJ_MODEL_CONFIG" not in globals():
        raise RuntimeError("Prepare and start ALLaM first.")
    metadata = _allam_read(SARJ_MODEL_CONFIG)
    _allam_check_configuration(metadata)
    launch = _allam_read(Path(SARJ_SERVER_DIR) / "launch.json")
    if (launch.get("status") != "ready"
            or launch.get("reported_model", {}).get("id") != ALLAM_SERVED
            or launch.get("reported_model", {}).get("max_model_len") != ALLAM_CONTEXT):
        raise RuntimeError("Supply a ready ALLaM launch record.")
    run = SARJ_ROOT / "runs" / f"allam-arabic-smoke-{_allam_stamp()}"
    run.mkdir(parents=True, exist_ok=False)
    _allam_write(run / "model_config.json", metadata)
    _allam_write(run / "server_launch.json", launch)
    payload = {"model": ALLAM_SERVED, "messages": metadata["probe"]["messages"],
        "temperature": 0.7, "top_p": 0.8, "top_k": 20, "seed": 0,
        "max_tokens": 512, "n": 1, "stream": False,
        "add_generation_prompt": True, "add_special_tokens": False,
        "chat_template_kwargs": {}}
    result = _allam_http("/v1/chat/completions", run, payload, timeout=180)
    choice = result["choices"][0]
    content = choice["message"].get("content")
    checks = {"response_model_matches": result.get("model") == ALLAM_SERVED,
              "one_choice": len(result["choices"]) == 1,
              "nonempty_content": isinstance(content, str) and bool(content.strip()),
              "finish_reason_stop": choice.get("finish_reason") == "stop",
              "local_server_token_counts_match": result.get("usage", {}).get("prompt_tokens") == metadata["probe"]["input_tokens"],
              "no_reasoning_content": not choice["message"].get("reasoning_content")}
    report = {"checks": checks, "software_smoke_passed": all(checks.values()),
              "usage": result.get("usage"), "finish_reason": choice.get("finish_reason"),
              "model_calls": 1, "automatic_retries": 0, "benchmark_task_score": None}
    _allam_write(run / "summary.json", report)
    print("Arabic response:", content)
    print("Checks:", json.dumps(checks, ensure_ascii=False))
    print("Usage:", result.get("usage"))
    print("Saved:", run)
    if not report["software_smoke_passed"]:
        raise RuntimeError("Smoke checks did not all pass. Inspect the saved request/response before running tasks.")
    SARJ_ALLAM_SMOKE_DIR = run
    return run
