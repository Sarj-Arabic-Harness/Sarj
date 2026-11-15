#!/usr/bin/env python3
"""Offline regression tests for pinned bundle installation and upgrades.

Small synthetic archives exercise preservation and failure behavior; no private
evidence, network, model calls, or Git operations are used.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import stat
import struct
import tempfile
import unittest
from unittest.mock import patch
import zipfile


MODULE_PATH = Path(__file__).resolve().parents[1] / "tools/install_bundle.py"
SPEC = importlib.util.spec_from_file_location("sarj_install_bundle_under_test", MODULE_PATH)
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)


class InstallBundleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="sarj-install-test-")
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.report = self.base / "report"
        self.website = self.report / "website"
        self.website.mkdir(parents=True)
        self.archive = self.base / "bundle.zip"
        self.app = self.website / "app.js"
        self.app.write_bytes(b"keep local application source")
        self.payload = {
            "sarj-results-local/data/manifest.json": b'{"models":["sol","luna"]}',
            "sarj-results-local/data/tasks/new.js": b"new task payload",
            "sarj-results-local/raw/sol/record.json": b'{"evidence":"new retained record"}',
            "sarj-results-local/app.js": b"archive application must be ignored",
        }
        self.make_archive()

    def pin(self):
        data = self.archive.read_bytes()
        (self.report / "bundle.json").write_text(json.dumps({
            "file_size_bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "archive_root": "sarj-results-local",
        }))

    def make_archive(self, extra=()):
        with zipfile.ZipFile(self.archive, "w", compression=zipfile.ZIP_STORED) as z:
            for name, content in self.payload.items():
                z.writestr(name, content)
            for name, content in extra:
                z.writestr(name, content)
        self.pin()

    def seed_old(self):
        old = {
            "data/manifest.json": b'{"run":"old"}',
            "data/tasks/stale.js": b"old task payload",
            "data/manual-note.txt": b"do not lose this local note",
            "raw/sol/record.json": b'{"evidence":"old retained record"}',
            "raw/owner-note.txt": b"local evidence annotation",
        }
        for name, content in old.items():
            target = self.website / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        return old

    def evidence_snapshot(self):
        result = {}
        for name in ("data", "raw"):
            root = self.website / name
            if root.is_symlink():
                result[name] = ("symlink", str(root.readlink()))
            elif root.exists():
                for p in root.rglob("*"):
                    relative = p.relative_to(self.website).as_posix()
                    if p.is_symlink():
                        result[relative] = ("symlink", str(p.readlink()))
                    elif p.is_file():
                        result[relative] = p.read_bytes()
        return result

    def assert_new_evidence(self):
        expected = {name.removeprefix("sarj-results-local/"): value
                    for name, value in self.payload.items()
                    if name.startswith(("sarj-results-local/data/", "sarj-results-local/raw/"))}
        self.assertEqual(self.evidence_snapshot(), expected)
        self.assertEqual(self.app.read_bytes(), b"keep local application source")

    def backups(self):
        root = self.report / ".evidence-backups"
        return sorted(p for p in root.iterdir() if p.is_dir()) if root.exists() else []

    def corrupt_member_bytes(self):
        with zipfile.ZipFile(self.archive) as z:
            item = z.getinfo("sarj-results-local/data/manifest.json")
            offset = item.header_offset
        content = bytearray(self.archive.read_bytes())
        filename_length, extra_length = struct.unpack_from("<HH", content, offset + 26)
        data_start = offset + 30 + filename_length + extra_length
        content[data_start] ^= 1
        self.archive.write_bytes(content)

    def test_fresh_install_only_installs_evidence(self):
        self.assertEqual(installer.install(self.archive, self.website), (3, 0))
        self.assert_new_evidence()
        self.assertFalse(self.backups())

    def test_identical_install_is_idempotent(self):
        installer.install(self.archive, self.website)
        before = self.evidence_snapshot()
        self.assertEqual(installer.install(self.archive, self.website), (0, 3))
        self.assertEqual(installer.install(self.archive, self.website, replace_old=True), (0, 3))
        self.assertEqual(before, self.evidence_snapshot())
        self.assertFalse(self.backups())

    def test_changed_existing_evidence_requires_explicit_upgrade(self):
        self.seed_old()
        before = self.evidence_snapshot()
        with self.assertRaisesRegex(ValueError, "Existing evidence differs"):
            installer.install(self.archive, self.website)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertFalse(self.backups())

    def test_upgrade_preserves_all_old_files_and_source(self):
        old = self.seed_old()
        self.assertEqual(installer.install(self.archive, self.website, replace_old=True), (3, 0))
        self.assert_new_evidence()
        backup, = self.backups()
        self.assertFalse(backup.is_relative_to(self.website))
        for name, value in old.items():
            self.assertEqual((backup / name).read_bytes(), value)
        self.assertFalse((self.website / "data/tasks/stale.js").exists())
        self.assertFalse((self.website / "raw/owner-note.txt").exists())
        self.assertEqual(installer.install(self.archive, self.website, replace_old=True), (0, 3))
        self.assertEqual(self.backups(), [backup])

    def test_same_size_tamper_rejected_before_upgrade(self):
        self.seed_old()
        before = self.evidence_snapshot()
        old_size = self.archive.stat().st_size
        self.corrupt_member_bytes()
        self.assertEqual(old_size, self.archive.stat().st_size)
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertFalse(self.backups())

    def test_corrupt_member_crc_rejected_even_when_whole_archive_is_pinned(self):
        self.seed_old()
        before = self.evidence_snapshot()
        self.corrupt_member_bytes()
        self.pin()
        with self.assertRaises(zipfile.BadZipFile):
            installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertFalse(self.backups())

    def test_archive_traversal_rejected_before_upgrade(self):
        self.seed_old()
        before = self.evidence_snapshot()
        self.make_archive([("sarj-results-local/data/../../escape.txt", b"outside")])
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertFalse((self.report / "escape.txt").exists())
        self.assertFalse(self.backups())

    def test_archive_symlink_rejected_before_upgrade(self):
        self.seed_old()
        before = self.evidence_snapshot()
        member = zipfile.ZipInfo("sarj-results-local/raw/link")
        member.create_system = 3
        member.external_attr = (stat.S_IFLNK | 0o777) << 16
        self.make_archive([(member, b"../../outside")])
        with self.assertRaisesRegex(ValueError, "Non-regular"):
            installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertFalse(self.backups())

    def test_archive_file_directory_collision_rejected_before_upgrade(self):
        self.seed_old()
        before = self.evidence_snapshot()
        self.make_archive([("sarj-results-local/raw/sol", b"cannot also be a directory")])
        with self.assertRaisesRegex(ValueError, "collision"):
            installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertFalse(self.backups())

    def test_destination_symlink_is_not_followed_or_backed_up(self):
        outside = self.base / "outside"
        outside.mkdir()
        (outside / "manifest.json").write_bytes(b"external data")
        (self.website / "data").symlink_to(outside, target_is_directory=True)
        before = self.evidence_snapshot()
        with self.assertRaisesRegex(ValueError, "symlink"):
            installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertEqual((outside / "manifest.json").read_bytes(), b"external data")
        self.assertFalse(self.backups())

    def test_backup_directory_symlink_is_rejected(self):
        self.seed_old()
        before = self.evidence_snapshot()
        outside = self.base / "external-backups"
        outside.mkdir()
        (self.report / ".evidence-backups").symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "backup location must be a real directory"):
            installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertEqual(list(outside.iterdir()), [])

    def test_second_tree_publish_failure_rolls_back_both_old_trees(self):
        self.seed_old()
        before = self.evidence_snapshot()
        rename = Path.rename
        injected = []

        def fail_once(source, target):
            target = Path(target)
            if target == self.website / "raw" and ".evidence-stage-" in str(source) and not injected:
                injected.append(True)
                raise OSError("injected second-tree publication failure")
            return rename(source, target)

        with patch.object(Path, "rename", fail_once):
            with self.assertRaisesRegex(OSError, "injected"):
                installer.install(self.archive, self.website, replace_old=True)
        self.assertTrue(injected)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertEqual(self.app.read_bytes(), b"keep local application source")

    def test_extraction_failure_preserves_existing_trees(self):
        self.seed_old()
        before = self.evidence_snapshot()
        original = zipfile.ZipFile.open
        reads = {}

        def fail_on_extract(z, name, *args, **kwargs):
            member = name.filename if isinstance(name, zipfile.ZipInfo) else name
            reads[member] = reads.get(member, 0) + 1
            if member == "sarj-results-local/raw/sol/record.json" and reads[member] == 2:
                raise OSError("injected extraction read failure")
            return original(z, name, *args, **kwargs)

        with patch.object(zipfile.ZipFile, "open", fail_on_extract):
            with self.assertRaisesRegex(OSError, "injected"):
                installer.install(self.archive, self.website, replace_old=True)
        self.assertEqual(self.evidence_snapshot(), before)
        self.assertFalse(self.backups())
        self.assertEqual(self.app.read_bytes(), b"keep local application source")


if __name__ == "__main__":
    unittest.main(verbosity=2)
