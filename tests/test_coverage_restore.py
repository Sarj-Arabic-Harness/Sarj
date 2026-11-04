"""Source cache and credential boundaries, without real network requests."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import urllib.request

from scripts.fetch_coverage_sources import RemoteParquet, SafeRedirect, restore, store_metadata
from scripts.source_bank import sha


class CoverageRestoreTests(unittest.TestCase):
    def test_cached_sources_need_no_token_and_make_no_network_requests(self):
        with patch.dict(os.environ, {}, clear=True), patch("scripts.fetch_coverage_sources.download") as network:
            result = restore()
        network.assert_not_called()
        self.assertEqual(result["restored"], 0)
        self.assertEqual(result["cached"], 321)
        self.assertFalse(result["credentials_saved"])

    def test_credentials_are_removed_on_cross_host_redirects(self):
        request = urllib.request.Request("https://huggingface.co/datasets/OUP/l2-bench/resolve/pinned/data.csv",
                                         headers={"Authorization": "Bearer redacted"})
        handler = SafeRedirect()
        cross = handler.redirect_request(request, None, 302, "Found", {}, "https://cdn.example.test/file")
        self.assertIsNone(cross.get_header("Authorization"))
        same = handler.redirect_request(request, None, 302, "Found", {}, "https://huggingface.co/same-host")
        self.assertEqual(same.get_header("Authorization"), "Bearer redacted")

    def test_remote_projection_checks_range_shape_and_content_hash(self):
        source = {"url": "https://example.test/pinned", "size": 4, "ranges": [{"start": 0, "end": 3, "sha256": sha(b"PAR1")}]}
        remote = RemoteParquet(source)
        with patch("scripts.fetch_coverage_sources.download", return_value=(b"PAR1", 206, "bytes 0-3/4")):
            self.assertEqual(remote.read(4), b"PAR1")
        remote.seek(0)
        with patch("scripts.fetch_coverage_sources.download", return_value=(b"evil", 206, "bytes 0-3/4")):
            with self.assertRaisesRegex(ValueError, "verification failed"): remote.read(4)
        with self.assertRaisesRegex(ValueError, "recipe changed"): remote.read(2)

    def test_cached_metadata_is_verified_without_silent_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "metadata.json"
            store_metadata(path, b"{}", sha(b"{}"))
            path.write_bytes(b"altered")
            with self.assertRaisesRegex(ValueError, "no silent repair"):
                store_metadata(path, b"{}", sha(b"{}"))
            self.assertEqual(path.read_bytes(), b"altered")


if __name__ == "__main__": unittest.main()
