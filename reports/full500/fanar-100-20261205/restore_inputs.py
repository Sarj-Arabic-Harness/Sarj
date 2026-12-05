"""Rebuild the exact benchmark inputs from a Git checkout, the authorized data release and the study overlay."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "output/fanar-qwen-100-parallel-20261205/bundle/source-checksums.json"
DATA_HASH = "1260cb5bcefd6bb0ca8bfb398975c828d20e361d810439047d1cbf4172fef6d9"

def build(repo, data, dest):
    if dest.exists():
        raise FileExistsError(dest)
    spec = json.loads(MANIFEST.read_bytes())
    wanted = spec["files"]
    with data.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != DATA_HASH:
            raise ValueError("Wrong Agent500 data archive")
    raw = subprocess.check_output(["git", "-C", str(repo), "ls-tree", "-rz", spec["base_commit"]])
    entries = (entry.split(b"\t", 1) for entry in raw.split(b"\0") if entry)
    blobs = {path.decode(): meta.split()[2] for meta, path in entries}
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temporary:
        stage = Path(temporary) / "benchmark"
        written = set()
        def save(name, content):
            path = stage / name
            if name in written or path.resolve().is_relative_to(stage.resolve()) is False:
                raise ValueError(name)
            if hashlib.sha256(content).hexdigest() != wanted[name]:
                raise ValueError("Input digest differs: " + name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            written.add(name)
        with tarfile.open(data, "r|gz") as stream:
            for member in stream:
                if member.isfile() and member.name in wanted:
                    save(member.name, stream.extractfile(member).read())
        with subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as git:
            try:
                for name in sorted(wanted.keys() - written):
                    overlay = ROOT / "benchmark-overlay" / name
                    if overlay.is_file():
                        save(name, overlay.read_bytes())
                        continue
                    git.stdin.write(blobs[name] + b"\n")
                    git.stdin.flush()
                    oid, kind, size = git.stdout.readline().split()
                    if oid != blobs[name] or kind != b"blob":
                        raise ValueError(name)
                    save(name, git.stdout.read(int(size)))
                    if git.stdout.read(1) != b"\n":
                        raise ValueError("Unexpected Git batch output")
            finally:
                git.stdin.close()
            if git.wait():
                raise RuntimeError("Git could not read the pinned benchmark")
        if len(written) != len(wanted):
            raise ValueError("Incomplete benchmark")
        stage.rename(dest)
    print(f"Verified and restored {len(written)} source files at {dest}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("data_bundle", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    build(args.repo, args.data_bundle, args.destination)
