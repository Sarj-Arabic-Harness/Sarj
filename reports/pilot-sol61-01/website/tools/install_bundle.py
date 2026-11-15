#!/usr/bin/env python3
"""Install this pilot's pinned evidence bundle without network or model calls.

Only data/ and raw/ are restored. Tracked website code is never replaced.
Run: python3 tools/install_bundle.py --archive /path/to/Sarj_Results_Explorer_Local.zip
Add --replace-old to back up and replace an earlier data/raw snapshot.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tempfile
import zipfile


CHUNK = 1024 * 1024


def digest_stream(stream) -> str:
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(CHUNK), b""):
        digest.update(chunk)
    return digest.hexdigest()


def digest_file(path: Path) -> str:
    with path.open("rb") as stream:
        return digest_stream(stream)


def check_destination(root: Path, target: Path) -> None:
    """Reject symlinks and non-directory parents before inspecting a file."""
    relative = target.relative_to(root)
    cursor = root
    for part in (None, *relative.parts[:-1]):
        if part is not None:
            cursor = cursor / part
        if cursor.is_symlink():
            raise ValueError(f"Destination directory is a symlink: {cursor}")
        if cursor.exists() and not cursor.is_dir():
            raise ValueError(f"Destination parent is not a directory: {cursor}")
    if target.is_symlink():
        raise ValueError(f"Destination file is a symlink: {target}")
    if target.exists() and not stat.S_ISREG(target.stat().st_mode):
        raise ValueError(f"Destination is not a regular file: {target}")
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Destination escapes the website directory: {target}")


def same_file(target: Path, size: int, digest: str) -> bool:
    return target.stat().st_size == size and digest_file(target) == digest


def exact_evidence_tree(website: Path, plan) -> bool:
    """Allow an identical replacement to be a no-op, but detect stale files."""
    expected = {target.relative_to(website) for _, target, _ in plan}
    for member, target, expected_digest in plan:
        if not target.exists() or not same_file(target, member.file_size, expected_digest):
            return False
    for name in ("data", "raw"):
        for directory, directories, files in os.walk(website / name, followlinks=False):
            for child in directories:
                if (Path(directory) / child).is_symlink():
                    return False
            for child in files:
                if (Path(directory) / child).relative_to(website) not in expected:
                    return False
    return True


def replace_evidence(bundle, website: Path, plan) -> tuple[int, int]:
    """Stage verified trees, retain old trees, and roll back a failed publish.

    Each directory rename is atomic. This is not a transactional swap for a
    concurrently serving web server: close the local viewer while upgrading.
    A rollback also retains any partially published new tree in the backup.
    """
    if exact_evidence_tree(website, plan):
        return 0, len(plan)
    backup_root = website.parent / ".evidence-backups"
    if backup_root.is_symlink() or (backup_root.exists() and not backup_root.is_dir()):
        raise ValueError("Evidence backup location must be a real directory")
    with tempfile.TemporaryDirectory(prefix=".evidence-stage-", dir=website.parent) as staging_name:
        staging = Path(staging_name)
        for member, target, expected_digest in plan:
            staged = staging / target.relative_to(website)
            staged.parent.mkdir(parents=True, exist_ok=True)
            with bundle.open(member) as source, staged.open("xb") as output:
                shutil.copyfileobj(source, output, length=CHUNK)
            if not same_file(staged, member.file_size, expected_digest):
                raise ValueError("Archive content changed during staged extraction")
            staged.chmod(0o644)

        # Staging has finished before the currently installed evidence moves.
        for name in ("data", "raw"):
            current = website / name
            if current.is_symlink() or (current.exists() and not current.is_dir()):
                raise ValueError("Existing evidence root must be a real directory: " + name)
        backup_root.mkdir(exist_ok=True)
        if backup_root.is_symlink() or not backup_root.is_dir():
            raise ValueError("Evidence backup location changed during staging")
        backup = Path(tempfile.mkdtemp(prefix="bundle-", dir=backup_root))
        moved, published = [], []
        try:
            for name in ("data", "raw"):
                current = website / name
                if current.exists():
                    current.rename(backup / name)
                    moved.append(name)
            for name in ("data", "raw"):
                (staging / name).rename(website / name)
                published.append(name)
        except BaseException as error:
            rollback_errors = []
            for name in reversed(published):
                try:
                    (website / name).rename(backup / ("failed-new-" + name))
                except OSError as rollback_error:
                    rollback_errors.append(str(rollback_error))
            for name in reversed(moved):
                try:
                    current = website / name
                    if current.exists() or current.is_symlink():
                        raise OSError("Destination appeared during rollback: " + str(current))
                    (backup / name).rename(current)
                except OSError as rollback_error:
                    rollback_errors.append(str(rollback_error))
            if rollback_errors:
                raise RuntimeError("Upgrade stopped; previous evidence remains in " + str(backup)
                    + ". Rollback could not complete: " + "; ".join(rollback_errors)) from error
            raise
        if moved:
            print("Previous evidence retained at " + str(backup))
        else:
            backup.rmdir()
        return len(plan), 0


def install(archive: Path, website: Path, *, replace_old: bool = False) -> tuple[int, int]:
    metadata = json.loads((website.parent / "bundle.json").read_text(encoding="utf-8"))
    size = metadata.get("file_size_bytes")
    digest = metadata.get("sha256")
    archive_root = metadata.get("archive_root")
    if (type(size) is not int or size <= 0 or not isinstance(digest, str)
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
            or not isinstance(archive_root, str)
            or not re.fullmatch(r"[A-Za-z0-9_-]+", archive_root)):
        raise ValueError("Invalid pinned bundle metadata")
    if archive.is_symlink():
        raise ValueError("The archive must be a regular file, not a symlink")
    if not archive.is_file():
        raise ValueError("The archive must be an existing regular file")
    if website.is_symlink() or not website.is_dir():
        raise ValueError("The website directory must be a real directory")

    # Retain one open archive handle through verification and extraction.
    with archive.open("rb") as source:
        info = os.fstat(source.fileno())
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("The archive is not a regular file")
        if info.st_size != size:
            raise ValueError(f"Archive size differs from the pinned {size} bytes")
        if digest_stream(source) != digest:
            raise ValueError("Archive SHA-256 differs from the pinned bundle")
        source.seek(0)

        with zipfile.ZipFile(source) as bundle:
            plan = []
            seen = set()
            selected_roots = set()
            planned_files = set()
            required_directories = set()
            for member in bundle.infolist():
                name = member.filename
                parts = name.rstrip("/").split("/")
                if (not parts or name.startswith("/") or "\\" in name
                        or "\x00" in name or any(p in ("", ".", "..") for p in parts)
                        or parts[0] != archive_root or name in seen):
                    raise ValueError(f"Unsafe or duplicate archive member: {name}")
                seen.add(name)
                kind = stat.S_IFMT(member.external_attr >> 16)
                expected_kind = stat.S_IFDIR if member.is_dir() else stat.S_IFREG
                if kind not in (0, expected_kind):
                    raise ValueError(f"Non-regular archive member: {name}")
                if member.is_dir() or len(parts) < 3 or parts[1] not in {"data", "raw"}:
                    continue
                relative = PurePosixPath(*parts[1:])
                parents = set(relative.parents) - {PurePosixPath(".")}
                if relative in required_directories or parents & planned_files:
                    raise ValueError(f"Archive file/directory collision: {name}")
                planned_files.add(relative)
                required_directories.update(parents)
                target = website.joinpath(*relative.parts)
                check_destination(website, target)
                with bundle.open(member) as stream:
                    expected_digest = digest_stream(stream)  # Also checks the member CRC.
                exists = target.exists()
                if exists and not same_file(target, member.file_size, expected_digest) and not replace_old:
                    raise ValueError(f"Existing evidence differs; preserved without changes: {relative}. "
                                     "Use --replace-old to back up and replace the earlier snapshot.")
                plan.append((member, target, expected_digest))
                selected_roots.add(parts[1])
            if selected_roots != {"data", "raw"}:
                raise ValueError("The pinned archive is missing data/ or raw/ evidence")

            # An open file descriptor does not prevent another process from
            # changing the archive during the verification pass. Bind the
            # extracted-member digests to the pinned archive again before writes.
            source.seek(0)
            if digest_stream(source) != digest:
                raise ValueError("Archive changed during verification; existing evidence preserved")

            if replace_old:
                return replace_evidence(bundle, website, plan)

            # Every member and existing destination has passed before any write.
            installed = skipped = 0
            for member, target, expected_digest in plan:
                check_destination(website, target)
                if target.exists():
                    if not same_file(target, member.file_size, expected_digest):
                        raise ValueError(f"Evidence changed during installation; preserved: {target}")
                    skipped += 1
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                check_destination(website, target)
                fd, temporary_name = tempfile.mkstemp(prefix=".sarj-install-", dir=target.parent)
                temporary = Path(temporary_name)
                try:
                    with os.fdopen(fd, "wb") as output, bundle.open(member) as stream:
                        while chunk := stream.read(CHUNK):
                            output.write(chunk)
                    if not same_file(temporary, member.file_size, expected_digest):
                        raise ValueError("Archive content changed during installation")
                    temporary.chmod(0o644)
                    check_destination(website, target)
                    try:
                        # Publish a complete file atomically without replacing anything.
                        os.link(temporary, target)
                        installed += 1
                    except FileExistsError:
                        check_destination(website, target)
                        if not same_file(target, member.file_size, expected_digest):
                            raise ValueError(f"Evidence appeared during installation; preserved: {target}")
                        skipped += 1
                finally:
                    temporary.unlink(missing_ok=True)
            return installed, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path, help="The downloaded, pinned website ZIP")
    parser.add_argument("--replace-old", action="store_true",
                        help="Back up existing data/raw outside website, then install the pinned snapshot")
    args = parser.parse_args()
    website = Path(__file__).absolute().parents[1]
    try:
        installed, skipped = install(args.archive.expanduser(), website, replace_old=args.replace_old)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f"Evidence bundle not installed completely: {error}", file=sys.stderr)
        return 1
    print(f"Installed {installed} evidence files; retained {skipped} identical files.")
    print(f"Open {website / 'index.html'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
