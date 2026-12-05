"""Inspect the two original studies and exercise the Fanar decoder without model inference."""
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path

from transformers import PreTrainedTokenizerFast
import xgrammar as xg
from sarj_harness.hermes import HERMES_ENVELOPE

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent / "fanar-qwen-100-parallel-20261205"
HISTORY = HERE.parents[1] / "Sarj/runs/paired-matched-trace-audit-20261204/matched-trials.csv"


def read(path):
    return json.loads(path.read_bytes())


def payload_hash(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                                     allow_nan=False).encode()).hexdigest()


def main():
    old = read(STUDY / "fanar-fix/replay.json")
    tok = Path.home() / ".cache/huggingface/hub/models--QCRI--Fanar-2-27B-Instruct/snapshots" / old["tokenizer_revision"] / "tokenizer.json"
    assert hashlib.sha256(tok.read_bytes()).hexdigest() == old["tokenizer_sha256"]
    assert hashlib.sha256(HERMES_ENVELOPE.encode()).hexdigest() == old["grammar_sha256"]
    hf = PreTrainedTokenizerFast(tokenizer_file=str(tok))
    info = xg.TokenizerInfo.from_huggingface(hf, stop_token_ids=old["stop_token_ids"])
    compiled = xg.GrammarCompiler(info).compile_structural_tag(HERMES_ENVELOPE)
    bitmask = xg.allocate_token_bitmask(1, info.vocab_size)
    conflict_records = {}
    bp = {}
    statuses = defaultdict(Counter)
    for marker in sorted((STUDY / "cluster-results").glob("gpu-*/*/*/*/*/*/complete.json")):
        attempt = marker.parent
        record, grade = (read(attempt / name) for name in ("record.json", "evaluation.json"))
        assert read(marker) == {"record_sha256":payload_hash(record), "evaluation_sha256":payload_hash(grade)}
        gpu = int(marker.relative_to(STUDY / "cluster-results").parts[0].split("-")[-1])
        model = "fanar" if gpu < 2 else "qwen"
        outcome = grade["status"] if grade["status"] != "scored" else ("passed" if grade["task_success"] else "failed")
        statuses[grade["domain"] + "/" + model][outcome] += 1
        cid = record["task_id"]
        if gpu >= 2 or (grade["domain"] != "government" and not cid.startswith("SARJ-HC3-")):
            continue
        events = [json.loads(line) for f in sorted(attempt.glob("harness-epoch-*.jsonl")) for line in f.read_text().splitlines()]
        if cid.startswith("SARJ-HC3-"):
            req = next(e["payload"] for e in reversed(events) if e["event"] == "model_request")
            assert all(t["strict"] is False for t in req["tools"])
            text = next(e["items"][0]["text"] for e in reversed(events) if e["event"] == "assistant_turn")
            assert '"sarj_ask_user"' in text and "</tool_call>" in text
            body = text.partition("<tool_call>")[2].partition("</tool_call>")[0].strip()
            try:
                json.loads(body)
            except json.JSONDecodeError:
                pass
            else:
                raise ValueError("Expected invalid original call")
            assert json.loads(body + "}")["name"] == "sarj_ask_user"  # Diagnostic only.
            ids = hf.encode(text, add_special_tokens=False, split_special_tokens=True)
            matcher = xg.GrammarMatcher(compiled)
            for t in ids:
                if not matcher.accept_token(t):
                    matcher.fill_next_token_bitmask(bitmask)
                    assert not (int(bitmask[0,t//32]) >> (t%32)) & 1
                    assert hf.decode([t]) == "</" and matcher.accept_string("}\n</tool_call>")
                    break
            else:
                raise ValueError("Malformed call accepted")
            writes = [e for e in record["trace"] if e["type"] == "tool_call" and e["name"].startswith("POST ") and e["committed"]]
            assert not writes
            bp[cid] = {"historical_grade": outcome, "premature_tag_blocked": True, "brace_allowed": True,
                       "committed_bp_writes": len(writes)}
            continue
        conflicts = repeats = 0
        previous = None
        for e in events:
            if e["event"] in ("started", "stopped"):
                previous = None
            if e["event"] != "external_response":
                continue
            receipt = e.get("value")
            msgs = receipt.get("messages", []) if isinstance(receipt, dict) else []
            tool = next((v for v in msgs if v.get("role") == "tool"), {})
            err = tool.get("content", {}).get("error", {})
            if tool.get("name") != "save_bundle" or err.get("code") != "CONFLICT" or err.get("commit_state") != "not_committed":
                previous = None
                continue
            call, = [v["tool_call"] for v in msgs if v.get("tool_call", {}).get("call_id") == tool["call_id"]]
            sig = payload_hash(call["arguments"])
            repeats += int(sig == previous)
            conflicts += 1
            previous = sig
        if conflicts:
            conflict_records[cid] = {"noncommitted_conflicts":conflicts, "consecutive_identical_repeats":repeats}
    with HISTORY.open() as stream:
        hist = list(csv.DictReader(stream))
    groups = defaultdict(list)
    for row in hist:
        if row["domain"] in {"commercial", "islamic"}:
            groups[row["domain"] + "/" + row["model"]].append(row)
    guides = {}
    for group, rows in sorted(groups.items()):
        only = [r["task_id"] for r in rows if r["dec_outcome"] == "failed" and r["dec_failed_checks"] == "observe_guide"]
        guides[group] = {"trials":len(rows), "only_failed_check_was_guide":len(only), "cases":sorted(only)}
    data = {"scope":"Archived Fanar/Qwen trials. Decoder masks checked locally. No new model scores.",
            "current_status":statuses, "blood_pressure_mask_checks":bp,
            "government_fanar_save_conflicts":conflict_records, "prior_matched_guide_only":guides}
    (HERE / "evidence.json").write_text(json.dumps(data, indent=2) + "\n")
    print("BP",len(bp),"government",len(conflict_records),sum(x["noncommitted_conflicts"] for x in conflict_records.values()),
          sum(x["consecutive_identical_repeats"] for x in conflict_records.values()),
          "guide only", {g:t["only_failed_check_was_guide"] for g,t in guides.items()})


if __name__ == "__main__":
    main()
