"""The release verifies distributable packet bytes and the clinical digest inventory separately."""

import csv
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from scripts.verify_seven_model_release import verify_packets, verify_result_files


class ReleasePacketTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.study = Path(temp.name)
        self.shards = self.study / "packet-shards"
        self.shards.mkdir()
        (self.study / "trajectories").mkdir()
        self.archive_path = self.shards / "packets-01.zip"
        self.payload = b'{"synthetic": true}'
        digest = hashlib.sha256(self.payload).hexdigest()
        self.native = {
            "a": {"domain": "education", "packet_sha256": digest},
            "b": {"domain": "healthcare", "packet_sha256": "1" * 64},
            "c": {"domain": "healthcare"},
        }
        self.inventory(self.native["b"]["packet_sha256"])
        with (self.study / "projected-packets.csv").open("w", newline="") as stream:
            csv.writer(stream).writerow(["run_id", "packet_sha256", "release_sha256"])
        with ZipFile(self.archive_path, "w") as archive:
            archive.writestr("packets/a.json", self.payload)

    def write_shard_manifest(self):
        shards = []
        for path in sorted(self.shards.glob("*.zip")):
            with ZipFile(path) as archive:
                shards.append({"path": path.relative_to(self.study).as_posix(), "bytes": path.stat().st_size,
                               "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "packets": len(archive.infolist())})
        manifest = {"projected_packet_shards": shards, "projected_packet_shard_limit_bytes": 2621440}
        (self.study / "trajectories/manifest.json").write_text(json.dumps(manifest))

    def verify(self):
        self.write_shard_manifest()
        verify_packets(self.study, self.native)

    def inventory(self, digest):
        with (self.study / "clinical-packets.csv").open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["run_id", "packet_sha256"])
            writer.writerow(["b", digest])

    def test_evidence_coverage_with_exclusion_and_private_packet(self):
        self.verify()
        self.inventory("2" * 64)
        with self.assertRaisesRegex(ValueError, "inventory mismatch"):
            self.verify()

    def test_tampered_packet_and_unexpected_private_payload(self):
        with ZipFile(self.archive_path, "w") as archive:
            archive.writestr("packets/a.json", b"altered")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            self.verify()
        with ZipFile(self.archive_path, "w") as archive:
            archive.writestr("packets/a.json", self.payload)
            archive.writestr("packets/b.json", self.payload)
        with self.assertRaisesRegex(ValueError, "coverage differs"):
            self.verify()

    def test_projection_binds_published_bytes_and_original_digest(self):
        archive_path = self.archive_path
        original = self.native["a"]["packet_sha256"]
        public = {"publication": "nonclinical_judge_projection", "source_packet_sha256": original,
                  "evidence": {"synthetic": {"visibility": "reviewer_only", "publication": "digest_only",
                                             "source_evidence_sha256": "a" * 64}}}
        exported = json.dumps(public).encode()
        digest = hashlib.sha256(exported).hexdigest()
        projection = self.study / "projected-packets.csv"

        def record(run_id, source_digest, release_digest):
            with projection.open("w", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["run_id", "packet_sha256", "release_sha256"])
                writer.writerow([run_id, source_digest, release_digest])

        with ZipFile(archive_path, "w") as archive:
            archive.writestr("packets/a.json", exported)
        record("a", original, digest)
        self.verify()
        record("a", "2" * 64, digest)
        with self.assertRaisesRegex(ValueError, "original packet"):
            self.verify()
        record("a", original, "2" * 64)
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            self.verify()
        record("b", self.native["b"]["packet_sha256"], digest)
        with self.assertRaisesRegex(ValueError, "excluded or unknown"):
            self.verify()

        public["evidence"]["synthetic"]["state_anchors"] = {"fixture": "private"}
        unsafe = json.dumps(public).encode()
        with ZipFile(archive_path, "w") as archive:
            archive.writestr("packets/a.json", unsafe)
        record("a", original, hashlib.sha256(unsafe).hexdigest())
        with self.assertRaisesRegex(ValueError, "unredacted fields"):
            self.verify()

    def test_shard_digest_missing_and_duplicate_members_across_independent_zips(self):
        self.native["d"] = {"domain": "education", "packet_sha256": self.native["a"]["packet_sha256"]}
        with self.assertRaisesRegex(ValueError, "coverage differs"):
            self.verify()
        second = self.shards / "packets-02.zip"
        with ZipFile(second, "w") as archive:
            archive.writestr("packets/d.json", self.payload)
        self.verify()
        with ZipFile(second, "a") as archive:
            archive.writestr("packets/a.json", self.payload)
        with self.assertRaisesRegex(ValueError, "size or digest mismatch"):
            verify_packets(self.study, self.native)
        with self.assertRaisesRegex(ValueError, "coverage differs"):
            self.verify()

    def test_result_file_ledger_requires_exact_release_bytes_and_file_set(self):
        reports = self.study / "reports"
        reports.mkdir()
        data = reports / "sample.csv"
        data.write_bytes(self.payload)
        ledger = reports / "result-file-manifest.json"
        ledger.write_text(json.dumps({"released_file_sha256": {
            "reports/sample.csv": hashlib.sha256(self.payload).hexdigest()}}))
        verify_result_files(self.study)
        data.write_bytes(b"modified")
        with self.assertRaisesRegex(ValueError, "result digest mismatch"):
            verify_result_files(self.study)
        data.unlink()
        with self.assertRaisesRegex(ValueError, "file set differs"):
            verify_result_files(self.study)
