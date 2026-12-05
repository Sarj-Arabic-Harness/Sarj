"""Inspect the next-token mask at the first forbidden token in each original Fanar text call."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from transformers import PreTrainedTokenizerFast
import xgrammar as xg

from sarj_harness.hermes import HERMES_ENVELOPE

HERE = Path(__file__).resolve().parent


def main():
    audit = json.loads((HERE / "replay.json").read_bytes())
    path = (Path.home() / ".cache/huggingface/hub/models--QCRI--Fanar-2-27B-Instruct/snapshots"
            / audit["tokenizer_revision"] / "tokenizer.json")
    assert sha256(path.read_bytes()).hexdigest() == audit["tokenizer_sha256"]
    tokenizer = PreTrainedTokenizerFast(tokenizer_file=str(path))
    stops = audit["stop_token_ids"]
    info = xg.TokenizerInfo.from_huggingface(tokenizer, stop_token_ids=stops)
    compiled = xg.GrammarCompiler(info).compile_structural_tag(HERMES_ENVELOPE)
    mask = xg.allocate_token_bitmask(1, info.vocab_size)

    def mask_allows(token):
        return bool((mask[0, token // 32].item() >> (token % 32)) & 1)

    def ids(text):
        return tokenizer.encode(text, add_special_tokens=False, split_special_tokens=True)

    brace, = ids("}")
    results = []
    for row in audit["archived_outputs_rejected_at_decode_and_flagged_on_replay"]:
        case = row["native_case"]
        ref, = (HERE.parent / "cluster-results").glob(f"gpu-[01]/*/*/{case}/*/*/harness-epoch-001.jsonl")
        events = [json.loads(line) for line in ref.read_text().splitlines()]
        req = next(e["payload"] for e in reversed(events) if e["event"] == "model_request")
        res = next(e["payload"] for e in reversed(events) if e["event"] == "model_response")
        text = next(e["items"] for e in reversed(events) if e["event"] == "assistant_turn")[0]["text"]
        assert sha256(text.encode()).hexdigest() == row["output_sha256"]
        m = xg.GrammarMatcher(compiled)
        for pos, token in enumerate([*ids(text), stops[0]]):
            if m.accept_token(token):
                continue
            # accept_token returning False leaves the prefix intact. Read the actual pre-sampling bit.
            m.fill_next_token_bitmask(mask)
            assert not mask_allows(token)
            item = {"case": case, "first_forbidden_retokenized_position": pos,
                    "token_id": token, "token_text": tokenizer.decode([token]),
                    "token_allowed_by_generation_mask": False, "brace_allowed": mask_allows(brace),
                    "provider_status": res["status"], "reported_output_tokens": res["usage"]["output_tokens"],
                    "requested_output_cap": req["max_output_tokens"]}
            if row["complete_tag_missing_outer_brace"]:
                assert item["brace_allowed"] and not any(mask_allows(t) for t in stops)
                assert m.accept_token(brace)
                # Following a legal brace, the closing Hermes tag and a real end of turn are available.
                assert m.accept_string("\n</tool_call>") and m.accept_token(stops[0])
            results.append(item)
            break
        else:
            raise AssertionError("No forbidden decision for " + case)
    assert len(results) == len(audit["archived_outputs_rejected_at_decode_and_flagged_on_replay"])
    assert all(r["provider_status"] == "completed" and r["reported_output_tokens"] < r["requested_output_cap"] for r in results)
    receipt = {"grammar_sha256": sha256(HERMES_ENVELOPE.encode()).hexdigest(), "tokenizer_sha256": audit["tokenizer_sha256"],
               "source": "Retokenized archived visible assistant output. The provider did not save raw logits or token IDs.",
               "real_model_generations": 0, "sampled_tokens": 0, "blocked_during_token_selection": len(results),
               "missing_brace_cases_with_legal_json_completion": sum(r["complete_tag_missing_outer_brace"]
                       for r in audit["archived_outputs_rejected_at_decode_and_flagged_on_replay"]),
               "first_forbidden_tokens": dict(Counter(r["token_text"] for r in results)), "cases": results}
    (HERE / "generation-mask.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(len(results), receipt["missing_brace_cases_with_legal_json_completion"], receipt["first_forbidden_tokens"])
    print(min(r["reported_output_tokens"] for r in results), max(r["reported_output_tokens"] for r in results))


if __name__ == "__main__":
    main()
