"""Build a private runtime bundle from the frozen benchmark and its verified local fixtures."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
STUDY = PROJECT / "Sarj/runs/standalone-domain250-native-20261203"
CODE = PROJECT / "Sarj/runs/standalone-validation-20261204/canonical-checkout"
DATA = PROJECT / "Sarj/runs/local4-setup-20261121/readiness/offline-backup/restored/checkout"
BUNDLE = HERE / "bundle"
ROOT = BUNDLE / "benchmark"

def copy(src, dst):
    if not src.is_file() or src.is_symlink():
        raise ValueError(f"Missing or linked source file: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def main():
    if BUNDLE.exists():
        raise SystemExit("Use the existing staged bundle or stage in a new directory")
    dirs = ["configs","domains","evaluation","examples","integrations","packs","runtime","scripts",
            "templates","translations","verification","pilot","benchmark","curated","expansion",
            "benchmark.current.json","pyproject.toml","uv.lock"]
    raw = subprocess.check_output(["git","ls-files","-z","--",*dirs],cwd=CODE)
    staged = {}
    for name in raw.decode().strip('\0').split('\0'):
        path = Path(name)
        if path.name.startswith(".env") or path.suffix in {".pem", ".key"}:
            raise ValueError("Unexpected credential-like file in tracked snapshot")
        src, dst = CODE/path, ROOT/path
        copy(src, dst)
        staged[name] = sha(dst)
    # All 200 core tasks are validated by the existing pack before selecting a subset.
    # Preserve the offline bundle data required by its source and provenance checks.
    for rel in ["packs/agent500/ar/tasks.json", "runs/curated-fhir", "runs/expansion-100-20261031"]:
        source = DATA/rel
        files = source.rglob("*") if source.is_dir() else [source]
        for p in files:
            if not p.is_file(): continue
            path = p.relative_to(DATA)
            dst = ROOT/path
            if dst.exists() and sha(dst) != sha(p): raise ValueError(f"Source conflict: {path}")
            copy(p, dst)
            staged[str(path)] = sha(dst)
    harness = PROJECT/"Sarj-Harness/dist/sarj_agent_harness-0.5.0.dev1-py3-none-any.whl"
    copy(harness, BUNDLE/harness.name)
    copy(STUDY/"templates/fanar-native-history.jinja",BUNDLE/"templates/fanar-native-history.jinja")
    serve=json.loads((STUDY/"serving.json").read_bytes())
    clean={}
    for key, v in serve.items():
        args=v["argv"]; clean[key]={"model":args[args.index("serve")+1],"revision":v["revision"],
            "image":v["image"], "serve_args":args[args.index("serve"):],
            "template_sha256":v["fanar_template_sha256"]}
    (BUNDLE/"deployments.json").write_text(json.dumps(clean,indent=2)+"\n")
    if sha(BUNDLE/"templates/fanar-native-history.jinja") != clean["fanar"]["template_sha256"]:
        raise ValueError("Fanar template digest differs from frozen serving config")
    (BUNDLE/"source-checksums.json").write_text(json.dumps({"files":staged,"harness_wheel_sha256":sha(harness),
        "base_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=CODE,text=True).strip()},sort_keys=True)+"\n")
    print("Staged",len(staged),"benchmark files and the pinned wheel",flush=True)

if __name__ == "__main__":
    main()
