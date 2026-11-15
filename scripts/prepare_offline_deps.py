"""Prepare the pinned tokenizer used by Inspect's real offline mock provider.

No model request or download is made. The public encoding is included in the
portable export so a fresh host does not depend on an ambient tiktoken cache.
"""
from __future__ import annotations

import argparse
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
ENCODING = "o200k_base"
SOURCE_URL = "https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
EXPECTED_SHA256 = "446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"
BUNDLE_REF = "verification/tokenizers/o200k_base.tiktoken"
CACHE_DIRECTORY_REF = ".venv/share/sarj-tokenizers"
CACHE_NAME = hashlib.sha1(SOURCE_URL.encode("utf-8")).hexdigest()


def _safe_path(root, relative):
    path = root / relative
    if any(item.is_symlink() for item in (path, *path.parents)
           if item == root or item.is_relative_to(root)):
        raise ValueError("Tokenizer path must not contain a symlink: " + relative)
    return path


def _verified_bytes(path, label):
    if not path.is_file():
        raise ValueError(label + " is missing: " + str(path))
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != EXPECTED_SHA256:
        raise ValueError(label + " hash differs; the existing file was preserved: " + str(path))
    return content


def prepare_offline_deps(root=ROOT):
    root = Path(root).resolve(strict=True)
    bundled = _safe_path(root, BUNDLE_REF)
    content = _verified_bytes(bundled, "Bundled tokenizer")
    cache = _safe_path(root, CACHE_DIRECTORY_REF)
    cached = _safe_path(root, CACHE_DIRECTORY_REF + "/" + CACHE_NAME)
    created = False
    if cached.exists():
        _verified_bytes(cached, "Existing tokenizer cache")
    else:
        cache.mkdir(parents=True, exist_ok=True)
        fd, temporary_name = tempfile.mkstemp(prefix=".tokenizer-", dir=cache)
        temporary = Path(temporary_name)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            # A link creates the complete file atomically and never replaces
            # another process's file. A conflicting file must pass its hash.
            try:
                os.link(temporary, cached)
                created = True
            except FileExistsError:
                _safe_path(root, CACHE_DIRECTORY_REF + "/" + CACHE_NAME)
                _verified_bytes(cached, "Existing tokenizer cache")
        finally:
            temporary.unlink(missing_ok=True)
    _verified_bytes(cached, "Prepared tokenizer cache")
    os.environ["TIKTOKEN_CACHE_DIR"] = str(cache)

    import tiktoken
    from tiktoken_ext.openai_public import o200k_base
    # Construct directly as well as warming the registry: a previously loaded
    # encoding must not hide a broken on-disk setup during this check.
    with patch("tiktoken.load.read_file", side_effect=RuntimeError("Offline tokenizer validation cannot download")):
        actual = tiktoken.Encoding(**o200k_base())
        sample = "اختبار عربي لخدمة العملاء"
        tokens = actual.encode(sample, disallowed_special=())
        if not tokens or actual.decode(tokens) != sample:
            raise RuntimeError("Bundled tokenizer did not round-trip Arabic text")
        if tiktoken.get_encoding(ENCODING).encode(sample, disallowed_special=()) != tokens:
            raise RuntimeError("Loaded tokenizer differs from the prepared encoding")

    return {"status": "ready", "encoding": ENCODING, "source_url": SOURCE_URL,
            "bundled_ref": BUNDLE_REF, "cache_ref": cached.relative_to(root).as_posix(),
            "sha256": EXPECTED_SHA256, "bytes": len(content), "cache_created": created,
            "tiktoken_version": version("tiktoken"), "arabic_roundtrip_verified": True,
            "download_requests": 0, "model_requests_made": 0,
            "validation": "Actual tiktoken encoding loaded with download access blocked"}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    try:
        report = prepare_offline_deps(args.root)
    except (OSError, ValueError, RuntimeError, ImportError) as exc:
        print(json.dumps({"status": "blocked", "error": str(exc), "model_requests_made": 0}))
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
