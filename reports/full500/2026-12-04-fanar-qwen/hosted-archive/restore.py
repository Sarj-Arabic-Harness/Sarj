"""Restore and verify the matched hosted trial evidence in a fresh directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tarfile
import tempfile


ARCHIVE = Path(__file__).resolve().parent
CHUNK = 1 << 20


def check(condition, message):
    if not condition:
        raise ValueError(message)


def transfer(src, dest, *hashers):
    size = 0
    while chunk := src.read(CHUNK):
        size += len(chunk)
        for hasher in hashers:
            hasher.update(chunk)
        if dest is not None:
            dest.write(chunk)
    return size


def canonical_digest(path):
    value = json.loads(path.read_bytes())
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(data.encode()).hexdigest()


def private_path(root, relative):
    path = PurePosixPath(relative)
    check(not path.is_absolute() and path.parts and ".." not in path.parts and
          path.as_posix() == relative and "\\" not in relative, "Invalid archived path")
    return root.joinpath(*path.parts)


def decrypt(index, passphrase, scratch):
    home = scratch / "gnupg"
    home.mkdir(mode=0o700)
    clear = scratch / "archive.tar.gz"
    cmd = ["gpg", "--no-options", "--homedir", str(home), "--batch", "--no-symkey-cache", "--quiet",
           "--pinentry-mode", "loopback", "--passphrase-file", str(passphrase), "--decrypt"]
    total_hash = hashlib.sha256()
    total_bytes = 0
    with clear.open("xb") as output, subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=output) as proc:
        try:
            for number, part in enumerate(index["parts"], 1):
                name = f"evidence.gpg.part-{number:03d}"
                check(part["file"] == name, "Unexpected ciphertext part name")
                part_hash = hashlib.sha256()
                with (ARCHIVE / name).open("rb") as src:
                    size = transfer(src, proc.stdin, part_hash, total_hash)
                check(size == part["bytes"] and part_hash.hexdigest() == part["sha256"], "Ciphertext part mismatch")
                total_bytes += size
        finally:
            proc.stdin.close()
        check(proc.wait() == 0, "OpenPGP decryption or integrity check failed")
    check(total_bytes == index["ciphertext_bytes"] and total_hash.hexdigest() == index["ciphertext_sha256"],
          "Ciphertext inventory mismatch")
    return clear


def restore_files(clear, index, scratch, output):
    blobs = scratch / "blobs"
    blobs.mkdir()
    with tarfile.open(clear, "r|gz") as package:
        member = package.next()
        check(member and member.isfile() and member.name == "manifest.json" and member.size <= 32 * CHUNK,
              "Archive must start with its inventory")
        data = package.extractfile(member).read()
        check(hashlib.sha256(data).hexdigest() == index["manifest_sha256"], "Protected inventory checksum mismatch")
        inventory = json.loads(data)
        expected = {f["sha256"]: f["bytes"] for f in inventory["files"].values()}
        check(len(expected) == index["unique_contents"] and len(inventory["files"]) == index["file_count"],
              "Protected file counts differ")
        while (member := package.next()) is not None:
            digest = member.name.removeprefix("blobs/")
            check(member.isfile() and member.name == "blobs/" + digest and len(digest) == 64 and
                  all(c in "0123456789abcdef" for c in digest) and expected.pop(digest, None) == member.size,
                  "Invalid or repeated archive member")
            checksum = hashlib.sha256()
            with (blobs / digest).open("xb") as f:
                transfer(package.extractfile(member), f, checksum)
            check(checksum.hexdigest() == digest, "Archived file checksum mismatch")
        check(not expected, "Missing archive members")
    for relative in inventory["directories"]:
        private_path(output, relative).mkdir(parents=True, exist_ok=True)
    for relative, info in inventory["files"].items():
        target = private_path(output, relative)
        target.parent.mkdir(parents=True, exist_ok=True)
        digest = hashlib.sha256()
        with (blobs / info["sha256"]).open("rb") as src, target.open("xb") as dest:
            size = transfer(src, dest, digest)
        check(size == info["bytes"] and digest.hexdigest() == info["sha256"], "Restored file mismatch")
        os.chmod(target, 0o700 if info["executable"] else 0o600)
    ids = set()
    model_tasks = {}
    for trial in inventory["trials"]:
        folder = private_path(output, trial["folder"])
        record = json.loads((folder / "record.json").read_bytes())
        grade = json.loads((folder / "evaluation.json").read_bytes())
        marker = json.loads((folder / "complete.json").read_bytes())
        for filename in ("record", "evaluation"):
            check(canonical_digest(folder / (filename + ".json")) == marker[filename + "_sha256"],
                  "Committed trial evidence mismatch")
        check(record["run_id"] == grade["run_id"] == trial["run_id"] and trial["run_id"] not in ids,
              "Invalid or duplicate run ID")
        ids.add(trial["run_id"])
        tasks = model_tasks.setdefault(trial["model"], set())
        check(trial["public_task_id"] not in tasks, "Repeated task for one model")
        tasks.add(trial["public_task_id"])
    check(len(ids) == index["trial_count"] == 500 and set(model_tasks) == {"sol", "sonnet"}
          and len(model_tasks["sol"]) == 250 and model_tasks["sol"] == model_tasks["sonnet"],
          "Matched trial population mismatch")
    (output / "hosted-inventory.json").write_bytes(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--passphrase-file", type=Path, required=True)
    parser.add_argument("--destination", type=Path, required=True)
    args = parser.parse_args()
    destination = args.destination.absolute()
    if destination.exists() or destination.is_symlink():
        parser.error("the destination must be a new directory")
    index = json.loads((ARCHIVE / "index.json").read_bytes())
    check(index["format"] == "sarj-hosted-selected-openpgp-v1", "Unknown archive format")
    os.umask(0o077)
    with tempfile.TemporaryDirectory(prefix=".sarj-restore-", dir=destination.parent) as name:
        scratch = Path(name)
        clear = decrypt(index, args.passphrase_file.resolve(strict=True), scratch)
        output = scratch / "verified"
        output.mkdir()
        restore_files(clear, index, scratch, output)
        destination.mkdir(mode=0o700)
        output.replace(destination)
    print(f"Verified {index['file_count']} files and {index['trial_count']} distinct selected runs.")


if __name__ == "__main__":
    main()
