#!/usr/bin/env python3
"""Validate the portable site against its retained evidence, without dependencies.

Run from any directory: python3 tests/validate_site.py
Set SARJ_SOURCE_ZIP to also byte-check retained files against the original export.
This checks data provenance and offline packaging; browser interaction checks are
documented separately and do not make model or provider calls.
"""
from __future__ import annotations

import hashlib
from datetime import datetime
from html.parser import HTMLParser
import json
import os
from pathlib import Path, PurePosixPath
import re
import unittest
from urllib.parse import unquote, urlsplit
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SHARED_REF = re.compile(r"S\[(\d+)\]")
SHARED_ASSIGNMENT = re.compile(r"S\[(\d+)\]=")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_script_json(path, kind):
    """Read JSON plus backward shared-value references; never execute scripts."""
    text = path.read_text(encoding="utf-8").strip()
    shared = None
    decoder = json.JSONDecoder()

    def value_at(pos):
        while text[pos].isspace():
            pos += 1
        if text.startswith("S[", pos):
            ref = SHARED_REF.match(text, pos)
            if not ref or int(ref[1]) >= len(shared):
                raise AssertionError(f"Invalid shared-value reference: {path}")
            return shared[int(ref[1])], ref.end()
        if text[pos] == "[":
            values = []
            pos += 1
            while text[pos].isspace():
                pos += 1
            if text[pos] == "]":
                return values, pos + 1
            while True:
                value, pos = value_at(pos)
                values.append(value)
                while text[pos].isspace():
                    pos += 1
                if text[pos] == "]":
                    return values, pos + 1
                if text[pos] != ",":
                    raise AssertionError(f"Invalid array literal: {path}")
                pos += 1
        if text[pos] == "{":
            values = {}
            pos += 1
            while text[pos].isspace():
                pos += 1
            if text[pos] == "}":
                return values, pos + 1
            while True:
                while text[pos].isspace():
                    pos += 1
                key, pos = decoder.raw_decode(text, pos)
                if not isinstance(key, str) or key in values:
                    raise AssertionError(f"Invalid/duplicate object key: {path}")
                while text[pos].isspace():
                    pos += 1
                if text[pos] != ":":
                    raise AssertionError(f"Invalid object literal: {path}")
                value, pos = value_at(pos + 1)
                values[key] = value
                while text[pos].isspace():
                    pos += 1
                if text[pos] == "}":
                    return values, pos + 1
                if text[pos] != ",":
                    raise AssertionError(f"Invalid object separator: {path}")
                pos += 1
        return decoder.raw_decode(text, pos)

    if text.startswith("(()=>{const S="):
        shared, end = decoder.raw_decode(text, len("(()=>{const S="))
        if not isinstance(shared, list):
            raise AssertionError(f"Invalid shared-value table: {path}")
        if text[end:end + 1] != ";":
            raise AssertionError(f"Unexpected shared-value wrapper: {path}")
        end += 1
        while text.startswith("S[", end):
            assignment = SHARED_ASSIGNMENT.match(text, end)
            if not assignment or int(assignment[1]) != len(shared):
                raise AssertionError(f"Unexpected shared-value assignment: {path}")
            value, end = value_at(assignment.end())
            shared.append(value)
            if text[end:end + 1] != ";":
                raise AssertionError(f"Unexpected shared-value statement: {path}")
            end += 1
        text = text[end:]
    if kind == "manifest":
        match = re.match(r"(?:window\.)?SARJ_MANIFEST\s*=\s*", text)
        if not match:
            raise AssertionError(f"Unexpected manifest wrapper: {path}")
        obj, end = json.JSONDecoder().raw_decode(text, match.end())
        if text[end:].strip() not in ("", ";"):
            raise AssertionError(f"Executable content after manifest JSON: {path}")
        return obj
    match = re.match(r"(?:window\.)?SarjData\.registerTask\s*\(\s*", text)
    if not match:
        raise AssertionError(f"Unexpected task wrapper: {path}")
    task_id, end = json.JSONDecoder().raw_decode(text, match.end())
    match2 = re.match(r"\s*,\s*", text[end:])
    if not match2:
        raise AssertionError(f"Missing task payload: {path}")
    payload, end = value_at(end + match2.end())
    allowed_suffixes = (");})();",) if shared is not None else (")", ");")
    if text[end:].strip() not in allowed_suffixes:
        raise AssertionError(f"Executable content after task JSON: {path}")
    if payload.get("task_key", payload.get("task_id", payload.get("id"))) != task_id:
        raise AssertionError(f"Task ID differs from registration: {path}")
    return payload


def local_path(value):
    if not isinstance(value, str) or not value:
        raise AssertionError(f"Invalid local path: {value!r}")
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or parsed.query or parsed.fragment:
        raise AssertionError(f"Not a plain relative local file: {value}")
    decoded = unquote(parsed.path)
    pure = PurePosixPath(decoded)
    if pure.is_absolute() or ".." in pure.parts or "\\" in decoded:
        raise AssertionError(f"Unsafe relative file path: {value}")
    result = (ROOT / decoded).resolve()
    if not result.is_relative_to(ROOT.resolve()) or not result.is_file():
        raise AssertionError(f"Missing or escaping local file: {value}")
    return result


def sections_contain(detail, expected):
    """Match an exact source value anywhere inside the displayed sections."""
    def includes(value):
        if type(value) is type(expected) and value == expected:
            return True
        if isinstance(value, dict):
            return any(includes(v) for v in value.values())
        if isinstance(value, list):
            return any(includes(v) for v in value)
        return False
    return any(includes(section.get("data")) for section in detail.get("sections", []))


class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets = []
        self.inline_handlers = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script" and attrs.get("src"):
            self.assets.append(attrs["src"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.assets.append(attrs.get("href", ""))
        self.inline_handlers.extend(k for k in attrs if k.startswith("on"))


class SiteEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = read_script_json(ROOT / "data/manifest.js", "manifest")
        cls.summaries = cls.manifest["tasks"]
        cls.records = {}
        for path in (ROOT / "raw").rglob("record.json"):
            # Retained native_record.json is deliberately not a top-level record.
            cls.records[path.parent.parent.parent.name] = path
        if len(cls.records) != 100:
            raise AssertionError(f"Expected 100 original records, found {len(cls.records)}")
        span_file = next((ROOT / "raw").rglob("spans.jsonl"))
        cls.telemetry = [json.loads(line) for line in span_file.read_text().splitlines() if line.strip()]
        cls.telemetry_by_id = {
            s["context"]["span_id"].removeprefix("0x"): s for s in cls.telemetry
        }

    def payloads(self):
        for summary in self.summaries:
            path = local_path(summary["dataPath"])
            yield summary, read_script_json(path, "task")

    def test_01_complete_inventory_and_honest_metrics(self):
        self.assertEqual(len(self.summaries), 100)
        self.assertEqual(len({t["task_id"] for t in self.summaries}), 100)
        self.assertEqual(len(self.telemetry), 2110)
        self.assertEqual(len(self.telemetry_by_id), 2110)
        meta = self.manifest["meta"]
        for key, expected in {
            "tasks": 100, "spans": 2110, "modelCalls": 638, "toolCalls": 469,
            "userDispatchSpans": 89, "userTurns": 83,
            "inputTokens": 6160577, "outputTokens": 146970,
            "totalTokens": 6307547,
        }.items():
            self.assertEqual(meta[key], expected, key)
        self.assertIsNone(meta["costUsd"], "Unknown cost must not become zero")
        self.assertEqual(meta["evaluationStatuses"], {
            "pending_review": 69, "scored": 9, "unscored": 22,
        })
        span_count = 0
        for summary, payload in self.payloads():
            tid = summary["task_id"]
            with self.subTest(task=tid):
                self.assertEqual(payload["task_id"], tid)
                record = read_json(self.records[tid])
                root_source = self.telemetry_by_id[record["telemetry"]["span_id"]]
                root_start = datetime.fromisoformat(root_source["start_time"].replace("Z", "+00:00"))
                spans = payload["spans"]
                span_count += len(spans)
                ids = {s["id"] for s in spans}
                self.assertEqual(len(ids), len(spans))
                self.assertEqual(ids, set(payload["details"]))
                for span in spans:
                    self.assertIn(span["id"], self.telemetry_by_id)
                    if span.get("parentId"):
                        self.assertIn(span["parentId"], ids)
                    self.assertGreaterEqual(span["durationMs"], 0)
                    source = self.telemetry_by_id[span["id"]]
                    self.assertEqual(source["context"]["trace_id"].removeprefix("0x"), payload["traceId"])
                    start = datetime.fromisoformat(source["start_time"].replace("Z", "+00:00"))
                    end = datetime.fromisoformat(source["end_time"].replace("Z", "+00:00"))
                    self.assertAlmostEqual(span["durationMs"], (end - start).total_seconds() * 1000, delta=0.001)
                    self.assertAlmostEqual(span["startMs"], (start - root_start).total_seconds() * 1000, delta=0.001)
                    self.assertTrue(sections_contain(payload["details"][span["id"]], source), "Original OTel status/attributes are not preserved")
                self.assertEqual(payload["finalResponse"], record.get("final_response"))
                self.assertEqual(payload["evaluation"], read_json(self.records[tid].with_name("evaluation.json")))
        self.assertEqual(span_count, 2110)

    def test_02_every_link_is_a_real_local_file(self):
        checked = set()
        for ref in self.manifest.get("rawFiles", []):
            local_path(ref["path"])
            checked.add(ref["path"])
        for _, payload in self.payloads():
            refs = list(payload.get("rawFiles", [])) + list(payload.get("artifacts", []))
            for detail in payload["details"].values():
                refs.extend(detail.get("rawFiles", []))
            for ref in refs:
                value = ref.get("path")
                if value in checked:
                    continue
                path = local_path(value)
                checked.add(value)
                if isinstance(ref.get("size"), int):
                    self.assertEqual(path.stat().st_size, ref["size"], value)
        self.assertGreater(len(checked), 1900)

    def test_03_all_model_agent_and_tool_evidence_matches_source(self):
        counts = {"model": 0, "agent": 0, "tool": 0}
        for summary, payload in self.payloads():
            tid = summary["task_id"]
            record_path = self.records[tid]
            record = read_json(record_path)
            details = payload["details"]
            deliveries = {}
            for call_path in sorted((record_path.parent / "inference").glob("call-*")):
                delivery = read_json(call_path / "delivery.json")
                result = read_json(call_path / "result.json")
                agent_id = delivery["telemetry"]["span_id"]
                model_id = result["telemetry"]["span_id"]
                deliveries[agent_id] = delivery
                with self.subTest(task=tid, call=call_path.name):
                    self.assertEqual(self.telemetry_by_id[agent_id]["name"], "sarj.agent")
                    self.assertEqual(self.telemetry_by_id[model_id]["name"], "sarj.model")
                    self.assertIn(agent_id, details)
                    self.assertIn(model_id, details)
                    if delivery.get("action") is not None:
                        self.assertTrue(sections_contain(details[agent_id], delivery["action"]), "Displayed agent action differs from delivery")
                    candidates = [result.get(k) for k in ("model_output", "raw_response") if result.get(k) is not None]
                    self.assertTrue(any(sections_contain(details[model_id], x) for x in candidates), "Displayed response differs from model receipt")
                counts["agent"] += 1
                counts["model"] += 1
            trace = record.get("trace") or record.get("team_record", record.get("curation_record", {})).get("trace", [])
            reverse_ids = {v: k for k, v in record.get("tool_call_id_map", {}).items()}
            previous_agent = None
            originals = sorted((self.telemetry_by_id[s["id"]] for s in payload["spans"]), key=lambda x: x["start_time"])
            for source in originals:
                span_id = source["context"]["span_id"].removeprefix("0x")
                if source["name"] == "sarj.agent":
                    previous_agent = span_id
                if source["name"] != "sarj.tool":
                    continue
                action = deliveries[previous_agent]["action"]
                call_id = reverse_ids.get(action["call_id"], action["call_id"])
                calls = [e for e in trace if e.get("kind", e.get("type")) == "tool_call" and e.get("payload", e).get("call_id") == call_id]
                self.assertEqual(len(calls), 1, (tid, call_id))
                canonical = calls[0].get("payload", calls[0])
                self.assertEqual(canonical["arguments"], action["arguments"])
                if record.get("trace"):
                    output = canonical["observation"]
                else:
                    results = [e for e in trace if e.get("kind", e.get("type")) == "tool_result" and e.get("payload", e).get("call_id") == call_id]
                    self.assertEqual(len(results), 1, (tid, call_id))
                    output = results[0]["payload"]["result"]
                with self.subTest(task=tid, tool=action["name"], call=call_id):
                    rendered_span = next(s for s in payload["spans"] if s["id"] == span_id)
                    self.assertEqual(rendered_span["name"], action["name"], "Tool name must come from the verified call when OTel omitted it")
                    self.assertEqual(details[span_id]["title"], action["name"])
                    self.assertTrue(sections_contain(details[span_id], action["arguments"]), "Displayed tool input differs from canonical input")
                    self.assertTrue(sections_contain(details[span_id], output), "Displayed tool return differs from canonical output")
                counts["tool"] += 1
        self.assertEqual(counts, {"model": 638, "agent": 638, "tool": 469})

    def test_04_retained_government_artifact_hashes(self):
        checked = 0
        for tid, path in self.records.items():
            record = read_json(path)
            for name, expected in record.get("portable_artifacts", {}).get("files", {}).items():
                target = (path.parent / name).resolve()
                self.assertTrue(target.is_relative_to(path.parent.resolve()), name)
                self.assertTrue(target.is_file(), (tid, name))
                self.assertEqual(hashlib.sha256(target.read_bytes()).hexdigest(), expected, (tid, name))
                checked += 1
        self.assertEqual(checked, 85)

    def test_05_offline_assets_and_inert_rendering(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        parser = AssetParser()
        parser.feed(html)
        self.assertFalse(parser.inline_handlers)
        self.assertTrue(parser.assets)
        for asset in parser.assets:
            local_path(asset)
        js = (ROOT / "app.js").read_text(encoding="utf-8")
        for pattern in (
            r"\bfetch\s*\(", r"\bXMLHttpRequest\b", r"\bWebSocket\s*\(",
            r"\.innerHTML\s*=", r"\.outerHTML\s*=", r"\.insertAdjacentHTML\s*\(",
            r"\beval\s*\(", r"\bnew\s+Function\s*\(", r"document\.write\s*\(",
        ):
            self.assertIsNone(re.search(pattern, js), f"Unexpected executable or network sink: {pattern}")
        self.assertIn("textContent", js)
        css = (ROOT / "styles.css").read_text(encoding="utf-8")
        self.assertNotRegex(css, r"@import\s")
        self.assertNotRegex(css, r"url\s*\(\s*['\"]?https?:")

    @unittest.skipUnless(os.environ.get("SARJ_SOURCE_ZIP"), "Set SARJ_SOURCE_ZIP for original archive byte comparison")
    def test_06_retained_files_are_byte_identical_to_export(self):
        checked = 0
        with zipfile.ZipFile(os.environ["SARJ_SOURCE_ZIP"]) as archive:
            for member in archive.infolist():
                prefix = "sarj-results/runs/" + self.manifest["meta"]["run"] + "/"
                if member.is_dir() or not member.filename.startswith(prefix):
                    continue
                relative = member.filename[len("sarj-results/runs/"):]
                path = ROOT / "raw" / relative
                self.assertTrue(path.is_file(), f"Original run file was omitted: {relative}")
                self.assertEqual(path.stat().st_size, member.file_size, relative)
                self.assertEqual(hashlib.sha256(path.read_bytes()).digest(), hashlib.sha256(archive.read(member)).digest(), relative)
                checked += 1
        self.assertEqual(checked, self.manifest["meta"]["rawFileCount"])

    def test_07_user_replies_and_session_boundaries_are_recorded_evidence(self):
        matched, failed, resets = 0, 0, 0
        for summary, payload in self.payloads():
            tid = summary["task_id"]
            record_path = self.records[tid]
            record = read_json(record_path)
            trace = record.get("trace") or record.get("team_record", record.get("curation_record", {})).get("trace", [])
            asks = [e for e in trace if e.get("kind", e.get("type")) == "ask_user"]
            deliveries = {}
            for path in (record_path.parent / "inference").glob("call-*/delivery.json"):
                delivery = read_json(path)
                deliveries[delivery["telemetry"]["span_id"]] = delivery
            last_agent = None
            used_asks = set()
            for span in sorted(payload["spans"], key=lambda s: (s["startMs"], s["durationMs"])):
                if span["service"] == "sarj.agent":
                    last_agent = span["id"]
                detail = payload["details"][span["id"]]
                if span["service"] == "sarj.session_reset":
                    source = self.telemetry_by_id[span["id"]]
                    number = source["attributes"]["sarj.session_number"]
                    matches = [b for b in record["session_boundaries"] if b["session_number"] == number]
                    self.assertEqual(len(matches), 1)
                    self.assertTrue(sections_contain(detail, matches[0]))
                    resets += 1
                if span["service"] != "sarj.user":
                    continue
                question = deliveries[last_agent]["action"]["question"]
                response = next(s["data"] for s in detail["sections"] if s["id"] == "response")
                self.assertEqual(response["question"], question)
                matches = [e for e in asks if e["seq"] not in used_asks and e.get("payload", e).get("question") == question]
                if not matches:
                    self.assertEqual(record["termination"], "infrastructure_error")
                    self.assertEqual(response["status"], "not_recorded")
                    self.assertIsNone(response["reply"], "Failed simulator dispatch must not acquire a fabricated reply")
                    failed += 1
                    continue
                ask = matches[0]
                used_asks.add(ask["seq"])
                event = ask.get("payload", ask)
                if "reply" in event:
                    expected_reply = event["reply"]
                else:
                    reply_events = [e for e in trace if e.get("kind") == "user_message" and e["payload"].get("in_reply_to") == ask["seq"]]
                    expected_reply = [e["payload"].get("content") for e in reply_events] or None
                    self.assertEqual(response["reply_events"], reply_events)
                self.assertEqual(response["reply"], expected_reply)
                self.assertEqual(response["question_event"], ask)
                matched += 1
        self.assertEqual((matched, failed, resets), (67, 22, 2))

    def test_08_all_retained_files_match_integrity_index(self):
        index = read_json(ROOT / "data/raw-sha256.json")
        self.assertEqual(len(index), self.manifest["meta"]["rawFileCount"])
        self.assertEqual(len(index), 2407)
        for relative, expected in index.items():
            path = local_path(relative)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected, relative)


if __name__ == "__main__":
    unittest.main(verbosity=2)
