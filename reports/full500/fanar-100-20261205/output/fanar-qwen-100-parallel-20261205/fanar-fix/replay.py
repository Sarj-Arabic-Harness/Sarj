"""Verify Fanar dispatch and the interrupted population from the frozen receipts, on CPU."""
from collections import Counter
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

from transformers import PreTrainedTokenizerFast
import xgrammar as xg
from sarj_harness.deployment import load_deployment
from sarj_harness.hermes import HERMES_ENVELOPE, HERMES_RESPONSES

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "cluster-results"


def read(path):
    return json.loads(path.read_bytes())


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def main():
    deployment = load_deployment("fanar")
    file = Path.home() / ".cache/huggingface/hub/models--QCRI--Fanar-2-27B-Instruct/snapshots" / deployment.revision / "tokenizer.json"
    hf = PreTrainedTokenizerFast(tokenizer_file=str(file))
    stop_ids = [hf.convert_tokens_to_ids(tag) for tag in ("<eos>", "<end_of_turn>")]
    assert stop_ids == [1, 106]
    grammar = xg.GrammarCompiler(xg.TokenizerInfo.from_huggingface(hf, stop_token_ids=stop_ids)).compile_structural_tag(HERMES_ENVELOPE)

    def accepts(text):
        # Responses stores visible text. A printed stop-marker spelling is data here.
        tokens = hf.encode(text, add_special_tokens=False, split_special_tokens=True)
        answers = []
        for end in stop_ids:
            matcher = xg.GrammarMatcher(grammar)
            answers.append(all(matcher.accept_token(t) for t in tokens) and matcher.accept_token(end))
        assert answers[0] == answers[1], "Stop tokens disagree"
        return answers[0]

    def tag(value):
        return "<tool_call>\n" + json.dumps(value, ensure_ascii=False) + "\n</tool_call>"

    args = {"question": "هل توافق؟", "proposal": {"draft_id": "D-03", "content_sha256": "a0" * 32}}
    good = {"name": "sarj_ask_user", "arguments": args}
    canonical = tag(good)
    fixtures = {
        "ordinary_arabic": ("هل توافق على المسودة؟", True),
        "nested_arabic_proposal": (canonical, True),
        "arabic_preamble_and_call": ("سأسألك أولاً.\n" + canonical, True),
        "reversed_keys": (tag(dict(reversed(list(good.items())))), True),
        "wrong_unoffered_tool_and_arbitrary_payload": (tag({"name": "invented", "arguments": {"things": [0, True, None, "١"]}}), True),
        "missing_required_business_argument": (tag({"name": "sarj_ask_user", "arguments": {}}), True),
        "wrong_business_value_type": (tag({"name": "sarj_ask_user", "arguments": {"question": 4}}), True),
        "two_calls_left_to_controller": (canonical + "\n" + canonical, True),
        "bare_json_final": (json.dumps({"diagnosis": "توضيح", "hint": "تلميح"}, ensure_ascii=False), True),
        "unclosed_outer_object": (canonical.replace("}}}\n", "}}\n"), False),
        "unclosed_tag": (canonical.rsplit("</tool_call>", 1)[0], False),
        "raw_control_character_in_json_string": (canonical.replace("توافق", "ت\nوافق"), False),
        "non_object_arguments": (tag({"name": "sarj_ask_user", "arguments": [1, 2]}), False),
    }
    outcomes = {name: {"expected": expected, "observed": accepts(text)} for name, (text, expected) in fixtures.items()}
    assert all(c["expected"] == c["observed"] for c in outcomes.values()), outcomes
    markers = sorted(RESULTS.glob("gpu-*/*/*/*/trial-*/attempt-*/complete.json"), key=lambda p: p.stat().st_mtime_ns)
    baseline = read(RESULTS / "results.json")
    assert len(markers) == baseline["completed"] and not baseline["complete"]
    audit, flagged = [], []
    for marker in markers:
        root = marker.parent
        record, grade = read(root / "record.json"), read(root / "evaluation.json")
        assert read(marker) == {"record_sha256": digest(record), "evaluation_sha256": digest(grade)}
        gpu = int(marker.relative_to(RESULTS).parts[0].split("-")[1])
        model = "fanar" if gpu in (0, 1) else "qwen"
        simulator_calls = record.get("user_simulator", {}).get("inference_calls", [])
        audit.append({"native_case": record["task_id"], "model": model, "domain": grade["domain"],
                      "simulator_calls": len(simulator_calls), "grade": grade["status"]})
        if model != "fanar" or grade["domain"] != "education":
            continue
        assert record["error"] == "Final answer violates the public response schema"
        events = [json.loads(line) for trace in sorted(root.glob("harness-epoch-*.jsonl")) for line in trace.read_text().splitlines()]
        raw = next(e["payload"] for e in reversed(events) if e["event"] == "model_response")
        original = next(e["items"] for e in reversed(events) if e["event"] == "assistant_turn")
        # Trace redacts private reasoning. Its public message parts are unchanged.
        visible = {**raw, "output": [x for x in raw["output"] if x["type"] != "reasoning"]}
        items = HERMES_RESPONSES.response(visible).items
        assert items == original
        text = "\n".join(i["text"] for i in items if i["kind"] == "text")
        stop = HERMES_RESPONSES.text_dispatch_error(items)
        if "<tool_call>" not in text:
            assert stop is None and accepts(text)
            continue
        assert stop == "native_tool_call_returned_as_text"
        assert not accepts(text), record["task_id"]
        complete_tag = "</tool_call>" in text
        if complete_tag:
            body = text.split("<tool_call>", 1)[1].split("</tool_call>", 1)[0].strip()
            try:
                json.loads(body)
            except ValueError:
                pass
            else:
                raise AssertionError("Unexpected well-formed historical action")
            # Forensics only. Check one missing brace explains the parse error. Never dispatch or rescore.
            assert isinstance(json.loads(body + "}"), dict)
        flagged.append({"completion_index": len(audit), "native_case": record["task_id"],
                        "asked_user": '"sarj_ask_user"' in text, "complete_tag_missing_outer_brace": complete_tag,
                        "output_sha256": sha256(text.encode()).hexdigest(), "new_stop_on_replay": stop})
    def snapshot(n):
        rows = audit[:n]
        return {"completed": len(rows), "by_model_domain": dict(Counter(f"{r['model']}/{r['domain']}" for r in rows)),
                "simulator_calls": sum(r["simulator_calls"] for r in rows), "trials_with_simulator_calls": sum(bool(r["simulator_calls"]) for r in rows),
                "stopped_education_text_calls": sum(t["completion_index"] <= n for t in flagged),
                "of_those_ask_user": sum(t["completion_index"] <= n and t["asked_user"] for t in flagged)}
    report = {"xgrammar_version": version("xgrammar"), "transformers_version": version("transformers"),
              "tokenizer_revision": deployment.revision, "tokenizer_sha256": sha256(file.read_bytes()).hexdigest(),
              "grammar_sha256": sha256(HERMES_ENVELOPE.encode()).hexdigest(), "stop_token_ids": stop_ids,
              "first_69": snapshot(69), "at_shutdown": snapshot(len(audit)), "historical_grades": baseline["by_model"],
              "cpu_controls": outcomes, "archived_outputs_rejected_at_decode_and_flagged_on_replay": flagged,
              "fresh_model_inference_calls": 0}
    (HERE / "replay.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("first_69", "at_shutdown", "historical_grades")}), len(outcomes), "CPU controls")


if __name__ == "__main__":
    main()
