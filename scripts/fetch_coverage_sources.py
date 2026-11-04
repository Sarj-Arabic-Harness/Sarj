#!/usr/bin/env python3
"""Restore pinned local source caches; HF_TOKEN is read only from the environment.

This never accepts access conditions, bypasses a gate, stores a token, executes
upstream code or refreshes a pinned artifact silently. Public evidence is already
retained in coverage/artifacts. Oxford examples and two research projections stay
in ignored runs/ and are not published by this command.
"""
import concurrent.futures
import io
import json
import os
from pathlib import Path
import sys
import threading
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.coverage_corpus import CACHE, L2, read
from scripts.source_bank import sha


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        result = super().redirect_request(req, fp, code, msg, headers, newurl)
        if urllib.parse.urlsplit(req.full_url).netloc != urllib.parse.urlsplit(newurl).netloc:
            result.remove_header("Authorization")
        return result


def download(url, *, token=None, headers=None, limit=25_000_000):
    values = dict(headers or {})
    if token:
        if not url.startswith("https://huggingface.co/datasets/OUP/l2-bench/resolve/"):
            raise ValueError("Credential use is restricted to the Oxford source repository")
        values["Authorization"] = "Bearer " + token
    request = urllib.request.Request(url, headers=values)
    with urllib.request.build_opener(SafeRedirect()).open(request, timeout=60) as response:
        data = response.read(limit + 1)
        if len(data) > limit: raise ValueError("Bounded source download exceeded")
        return data, response.status, response.headers.get("Content-Range")


class RemoteParquet(io.RawIOBase):
    def __init__(self, source):
        self.source = source; self.size = source["size"]; self.pos = 0
        self.expected = {(r["start"], r["end"]): r["sha256"] for r in source["ranges"]}
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, offset, whence=0):
        self.pos = offset if whence == 0 else self.pos + offset if whence == 1 else self.size + offset
        if not 0 <= self.pos <= self.size: raise ValueError("Invalid source seek")
        return self.pos
    def read(self, count=-1):
        count = min(self.size - self.pos, count if count >= 0 else self.size - self.pos)
        if not count: return b""
        start = self.pos; end = start + count - 1
        if (start, end) not in self.expected: raise ValueError("Parquet projection recipe changed; use the pinned source-import dependency")
        raw, status, content_range = download(self.source["url"], headers={"Range": f"bytes={start}-{end}"}, limit=count)
        if status != 206 or len(raw) != count or content_range != f"bytes {start}-{end}/{self.size}" or sha(raw) != self.expected[(start, end)]:
            raise ValueError("Pinned source range verification failed")
        self.pos += count
        return raw


def project_tutorbench_text(projection):
    try: import pyarrow.parquet as pq
    except ImportError: raise ValueError("Projection rebuilding requires the pinned source-import extra") from None
    all_rows = []
    for source in projection["files"]:
        remote = RemoteParquet(source)
        table = pq.ParquetFile(remote).read(columns=source["columns"], use_threads=False)
        file_name = urllib.parse.urlsplit(source["url"]).path.split("/" + projection["revision"] + "/", 1)[1]
        for i, row in enumerate(table.to_pylist()):
            row["_upstream_file"] = file_name; row["_upstream_row"] = i; all_rows.append(row)
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in all_rows).encode()


def store_metadata(path, raw, expected):
    if sha(raw) != expected: raise ValueError("Source metadata recipe changed")
    if path.exists():
        if sha(path.read_bytes()) != expected: raise ValueError("Cached source metadata changed; no silent repair")
    else:
        path.write_bytes(raw)


def restore():
    metadata = read(ROOT / "coverage/rehydration.json")
    locks = {x["path"]: x["sha256"] for x in read(ROOT / "coverage/manifest.json")["artifacts"]}
    cached = 0; restored = 0
    count_lock = threading.Lock()
    token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN")
    CACHE.mkdir(parents=True, exist_ok=True); L2.mkdir(parents=True, exist_ok=True)
    def ensure(path, url, *, gated=False):
        nonlocal cached, restored
        ref = path.relative_to(ROOT).as_posix(); expected = locks[ref]
        if path.exists():
            if sha(path.read_bytes()) != expected: raise ValueError("Cached artifact differs: " + ref)
            with count_lock: cached += 1
            return
        if gated and not token: raise ValueError("Oxford data requires existing access and HF_TOKEN in the environment; keep the token out of chat and command arguments")
        raw, _, _ = download(url, token=token if gated else None)
        if sha(raw) != expected: raise ValueError("Pinned source artifact hash mismatch")
        path.parent.mkdir(parents=True, exist_ok=True); path.write_bytes(raw)
        with count_lock: restored += 1
    l2 = metadata["l2"]; rev = l2["revision"]
    def one(item):
        name = item["path"]
        if Path(name).is_absolute() or ".." in Path(name).parts: raise ValueError("Invalid source resource path")
        ensure(L2 / name, f"https://huggingface.co/datasets/OUP/l2-bench/resolve/{rev}/{name}", gated=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: list(pool.map(one, l2["files"]))
    manifest_bytes = json.dumps(l2, indent=2).encode()
    store_metadata(L2 / "download_manifest.json", manifest_bytes, locks["runs/local_sources/l2bench/download_manifest.json"])
    rev = metadata["tutoreval_revision"]
    for name, upstream in [("tutoreval.parquet", "data/train-00000-of-00001-d787727b4981fd44.parquet"), ("tutoreval_README.md", "README.md")]:
        ensure(CACHE / name, f"https://huggingface.co/datasets/princeton-nlp/TutorEval/resolve/{rev}/{upstream}")
    projection = metadata["tutorbench_projection"]; path = CACHE / "tutorbench_full_text.jsonl"
    expected = locks[path.relative_to(ROOT).as_posix()]
    if not path.exists():
        raw = project_tutorbench_text(projection)
        if sha(raw) != expected: raise ValueError("Full-release text projection changed")
        path.write_bytes(raw); restored += 1
    elif sha(path.read_bytes()) != expected: raise ValueError("Text projection cache changed")
    projection_bytes = json.dumps(projection, indent=2).encode()
    store_metadata(CACHE / "tutorbench_full_projection.json", projection_bytes, locks["runs/coverage-expansion-discovery/tutorbench_full_projection.json"])
    return {"status": "sources_available", "restored": restored, "cached": cached,
            "credentials_saved": False, "source_examples_published": False}


if __name__ == "__main__":
    try: print(json.dumps(restore(), indent=2))
    except urllib.error.HTTPError as exc: raise SystemExit("Source download failed: HTTP " + str(exc.code) + "; check source access. No token was saved.") from None
    except (ValueError, OSError, KeyError) as exc: raise SystemExit("Source restore error: " + str(exc)) from exc
