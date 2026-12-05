"""Restore the original run files from Git objects and the encrypted study archive."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parent
HASH = re.compile(r"[0-9a-f]{64}")


def read_git_blobs(repo, objects, content):
    with subprocess.Popen(
        ["git", "-C", repo, "cat-file", "--batch"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    ) as git:
        for digest, oid in objects.items():
            if not HASH.fullmatch(digest) or not re.fullmatch(r"[0-9a-f]{40}", oid):
                raise ValueError("Invalid object reference")
            git.stdin.write((oid + "\n").encode())
            git.stdin.flush()
            header = git.stdout.readline().decode().split()
            if len(header) != 3 or header[:2] != [oid, "blob"]:
                raise ValueError(f"Missing Git blob {oid}. Fetch the base revision from origin.")
            size = int(header[2])
            raw = git.stdout.read(size)
            if git.stdout.read(1) != b"\n" or len(raw) != size:
                raise ValueError(f"Incomplete Git object {oid}")
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f"Incorrect content in Git object {oid}")
            (content / digest).write_bytes(raw)
        git.stdin.close()
        if git.wait():
            raise RuntimeError("git cat-file failed")


def unpack(index, workspace, age, identity):
    ciphertext = workspace / "ciphertext.age"
    total = hashlib.sha256()
    with ciphertext.open("wb") as joined:
        for i, part in enumerate(index["parts"], 1):
            name = f"evidence.age.part-{i:03d}"
            if part["name"] != name:
                raise ValueError("Archive parts are out of order")
            raw = (ROOT / "archive" / name).read_bytes()
            if len(raw) != part["bytes"] or hashlib.sha256(raw).hexdigest() != part["sha256"]:
                raise ValueError(f"Incorrect archive part {name}")
            total.update(raw)
            joined.write(raw)
    if total.hexdigest() != index["ciphertext_sha256"] or ciphertext.stat().st_size != index["ciphertext_bytes"]:
        raise ValueError("Incomplete ciphertext")
    tar_path = workspace / "contents.tgz"
    subprocess.run([age, "-d", "-i", identity, "-o", tar_path, ciphertext], check=True)
    manifest = None
    with tarfile.open(tar_path, "r|gz") as tar:
        for item in tar:
            if not item.isfile():
                raise ValueError("Only regular archive members are supported")
            raw = tar.extractfile(item).read()
            digest = hashlib.sha256(raw).hexdigest()
            if item.name == "manifest.json" and manifest is None and digest == index["manifest_sha256"]:
                manifest = json.loads(raw)
            elif item.name == f"blobs/{digest}":
                with (workspace / digest).open("xb") as dest:
                    dest.write(raw)
            else:
                raise ValueError(f"Invalid archive member {item.name}")
    if manifest is None or manifest["base_commit"] != index["base_commit"]:
        raise ValueError("Missing study manifest or incorrect revision")
    return manifest


def restore(args):
    index = json.loads((ROOT / "archive/index.json").read_bytes())
    destination = args.destination.expanduser().resolve()
    if destination.exists():
        raise ValueError("Choose a new destination directory")
    destination.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", args.repo, "cat-file", "-e", index["base_commit"] + "^{commit}"], check=True)
    with tempfile.TemporaryDirectory(prefix=".sarj-restore-", dir=destination.parent) as temp:
        workspace = Path(temp)
        manifest = unpack(index, workspace, args.age, args.identity.expanduser())
        read_git_blobs(args.repo, manifest["git_blobs"], workspace)
        output = workspace / "restored"
        output.mkdir(mode=0o700)
        by_mode = {}
        for name, (digest, size, executable) in manifest["files"].items():
            path = PurePosixPath(name)
            if name != str(path) or path.is_absolute() or ".." in path.parts or not HASH.fullmatch(digest):
                raise ValueError("Invalid study path or hash")
            blob = workspace / digest
            if blob.stat().st_size != size:
                raise ValueError(f"Incorrect size for {name}")
            target = output / path
            target.parent.mkdir(parents=True, exist_ok=True)
            key = (digest, executable)
            if key in by_mode:
                os.link(by_mode[key], target)
            else:
                shutil.copyfile(blob, target)
                target.chmod(0o700 if executable else 0o600)
                by_mode[key] = target
        if len(manifest["files"]) != index["gpu_files"] + index["client_and_verification_files"]:
            raise ValueError("Incorrect study file count")
        if destination.exists():
            raise FileExistsError(destination)
        output.rename(destination)
    print(f"Restored {len(manifest['files']):,} verified files in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--identity", type=Path, required=True, help="authorized age identity file")
    parser.add_argument("--destination", type=Path, required=True, help="new output directory")
    parser.add_argument("--repo", type=Path, default=ROOT, help="Git checkout containing the benchmark base")
    parser.add_argument("--age", default="age", help="path to the age executable")
    restore(parser.parse_args())
