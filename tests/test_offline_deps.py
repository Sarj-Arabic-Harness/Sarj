"""Cold-cache regressions for actual Inspect mock-provider token counting."""
import asyncio
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from scripts.prepare_offline_deps import (
    BUNDLE_REF, CACHE_DIRECTORY_REF, CACHE_NAME, EXPECTED_SHA256,
    prepare_offline_deps,
)

ROOT = Path(__file__).resolve().parents[1]


class OfflineDependencyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sarj-cold-tokenizer-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.bundle = self.root / BUNDLE_REF
        self.bundle.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / BUNDLE_REF, self.bundle)
        self.cache = self.root / CACHE_DIRECTORY_REF / CACHE_NAME
        environment = patch.dict(os.environ, {"TIKTOKEN_CACHE_DIR": str(self.root / "unrelated-cache")})
        environment.start()
        self.addCleanup(environment.stop)

    def test_cold_cache_prepares_actual_encoding_and_real_mock_provider_without_network(self):
        from inspect_ai.model import ChatMessageUser, GenerateConfig, ModelOutput
        from inspect_ai.model._providers.mockllm import MockLLM
        self.assertFalse(self.cache.exists())
        with patch("requests.sessions.Session.request", side_effect=AssertionError("No network in offline validation")) as network:
            report = prepare_offline_deps(self.root)
            model = MockLLM("offline-regression", custom_outputs=[ModelOutput.from_content("mockllm", "إجابة تجريبية")])
            output, _ = asyncio.run(model.generate([ChatMessageUser(content="ما حالة طلبي؟")], [], "none", GenerateConfig()))
        network.assert_not_called()
        self.assertTrue(report["cache_created"])
        self.assertTrue(report["arabic_roundtrip_verified"])
        self.assertEqual(report["model_requests_made"], 0)
        self.assertEqual(report["download_requests"], 0)
        self.assertEqual(report["sha256"], EXPECTED_SHA256)
        self.assertEqual(os.environ["TIKTOKEN_CACHE_DIR"], str(self.cache.parent))
        self.assertEqual(self.cache.read_bytes(), self.bundle.read_bytes())
        self.assertEqual(output.completion, "إجابة تجريبية")
        self.assertGreater(output.usage.input_tokens, 0)
        self.assertGreater(output.usage.total_tokens, output.usage.input_tokens)

    def test_second_preparation_preserves_existing_valid_cache(self):
        prepare_offline_deps(self.root)
        before = self.cache.stat().st_mtime_ns
        report = prepare_offline_deps(self.root)
        self.assertFalse(report["cache_created"])
        self.assertEqual(self.cache.stat().st_mtime_ns, before)
        self.assertEqual(list(self.cache.parent.glob(".tokenizer-*")), [])

    def test_missing_bundle_fails_before_cache_creation(self):
        self.bundle.unlink()
        with self.assertRaisesRegex(ValueError, "Bundled tokenizer is missing"):
            prepare_offline_deps(self.root)
        self.assertFalse(self.cache.exists())

    def test_tampered_bundle_is_not_accepted_even_with_valid_cached_encoding(self):
        prepare_offline_deps(self.root)
        original = self.cache.read_bytes()
        self.bundle.write_bytes(b"changed tokenizer")
        with self.assertRaisesRegex(ValueError, "Bundled tokenizer hash differs"):
            prepare_offline_deps(self.root)
        self.assertEqual(self.cache.read_bytes(), original)

    def test_corrupt_existing_cache_is_preserved_and_never_redownloaded(self):
        self.cache.parent.mkdir(parents=True)
        self.cache.write_bytes(b"preserve this evidence")
        with patch("requests.sessions.Session.request", side_effect=AssertionError("No redownload")) as network:
            with self.assertRaisesRegex(ValueError, "Existing tokenizer cache hash differs"):
                prepare_offline_deps(self.root)
        network.assert_not_called()
        self.assertEqual(self.cache.read_bytes(), b"preserve this evidence")
        self.assertEqual(list(self.cache.parent.glob(".tokenizer-*")), [])

    def test_symlinked_bundle_or_cache_is_rejected(self):
        real = self.root / "real-tokenizer"
        self.bundle.rename(real)
        self.bundle.symlink_to(real)
        with self.assertRaisesRegex(ValueError, "symlink"):
            prepare_offline_deps(self.root)
        self.bundle.unlink()
        real.rename(self.bundle)
        self.cache.parent.mkdir(parents=True)
        self.cache.symlink_to(self.bundle)
        with self.assertRaisesRegex(ValueError, "symlink"):
            prepare_offline_deps(self.root)

    def test_attribution_matches_actual_bundled_bytes_and_preserves_license(self):
        source = json.loads((ROOT / "verification/tokenizers/source.json").read_text())
        self.assertEqual(source["sha256"], EXPECTED_SHA256)
        self.assertEqual(source["bytes"], self.bundle.stat().st_size)
        license_text = (ROOT / "verification/tokenizers" / source["license_file"]).read_text()
        self.assertIn("MIT License", license_text)
        self.assertIn("Copyright (c) 2022 OpenAI, Shantanu Jain", license_text)


if __name__ == "__main__":
    unittest.main()
