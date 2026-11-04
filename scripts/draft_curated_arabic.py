#!/usr/bin/env python3
"""Offline, context-preserving Arabic drafts; never certifies semantic equivalence.

Run in the documented separate translation environment. Model weights and all
source text stay local. Numbers/codes are audited and failures are explicit.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import time

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))
NUMBER = r"[-−]?(?:\d+(?:,\d{3})*(?:\.\d+)?|\.\d+|[½¼¾])(?:\.{3}|…)?"
VARIABLE = r"(?:\b[A-Za-z]\b|\b[A-Za-z]+_[A-Za-z0-9_]+\b|\b[A-Za-z][A-Za-z0-9]*\d[A-Za-z0-9]*\b|H[₀₁]|[αβγ])"
OPERAND = rf"(?:{NUMBER}(?:[A-Za-z]\b)?[²³⁴]?%?|{VARIABLE}[²³⁴]?)"
FORMULA = rf"(?<!\w){OPERAND}(?:\s*[+*/=<>×÷·−^≈≠≤≥–\-]\s*{OPERAND})+"
ATOMS = re.compile(rf"\b\d+(?:st|nd|rd|th)\b|\b[A-Za-z][A-Za-z0-9]*\d[A-Za-z0-9_-]*\b|https?://[^\s\"<>]+|{FORMULA}|\b[A-Za-z_][A-Za-z0-9_]*(?=\()|\b[A-Za-z]+_[A-Za-z0-9_]+\b|\bQ\d+\b|H[₀₁]|[αβγ≥≤≈≠²³⁴]|\b[xyzRCXpnr]\b|\b(?:GLU|CBG|BP|MRN|FHIR|JSON|KC|KCs|ALPHA|BETA|GAMMA|HS|LS|CS|CLT|PPF|GPA|RCT|mg/dL|mmHg)\b|(?<![A-Za-z0-9_]){NUMBER}(?:/\d+)?%?")
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def signature(text):
    normalized = text.translate(DIGITS)
    normalized = re.sub(r"(?<=[\u0600-\u06ff])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9])(?=[\u0600-\u06ff])", " ", normalized)
    values = ATOMS.findall(normalized)
    return Counter(re.sub(r"(?<=\d)(?:st|nd|rd|th)\b", "", value) for value in values)


def main():
    import torch
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--device", choices=["mps", "cpu"], default="mps" if torch.backends.mps.is_available() else "cpu")
    args = parser.parse_args()
    data = ROOT / "curated"
    inputs = json.loads((data / "translation_inputs.json").read_text())
    cache_path = data / "translations.ar.json"
    existing = json.loads(cache_path.read_text()) if cache_path.exists() else {"units": {}}
    tokenizer = AutoTokenizer.from_pretrained(str(ROOT / "runs/focused-bilingual-20261025/opus-model"), local_files_only=True)
    model = AutoModelForSeq2SeqLM.from_pretrained(str(ROOT / "runs/focused-bilingual-20261025/opus-model"), local_files_only=True, use_safetensors=True).eval().to(args.device)
    torch.manual_seed(20261025)
    print("Offline translation model ready", args.device, flush=True)
    segment_cache = ROOT / "runs/focused-bilingual-20261025/opus-segments.json"
    memo = json.loads(segment_cache.read_text()) if segment_cache.exists() else {}
    fallback_count = 0
    split_events = []
    def translate_batch(strings, depth=0):
        if not strings: return []
        encoded = tokenizer([">>ara<< " + re.sub(r"\b[A-Z]{2,}\b", lambda m: m.group() if signature(m.group()) else m.group().lower(), s) for s in strings], return_tensors="pt", padding=True, truncation=False).to(args.device)
        if encoded.input_ids.shape[-1] > 240: raise ValueError("Translation input segmentation exceeded the model research length bound")
        with torch.inference_mode():
            output = model.generate(**encoded, max_new_tokens=384, forced_eos_token_id=None, num_beams=4, do_sample=False)
        texts = [text.translate(DIGITS) for text in tokenizer.batch_decode(output, skip_special_tokens=True)]
        for index, tokens in enumerate(output):
            values = tokens.tolist()
            while values and values[-1] == tokenizer.pad_token_id: values.pop()
            if len(values) >= 385:
                words = strings[index].split()
                if depth >= 6 or len(words) < 6:
                    raise ValueError("Translation cannot finish faithfully within its bound; manual draft required")
                midpoint = len(words) // 2
                halves = [" ".join(words[:midpoint]), " ".join(words[midpoint:])]
                texts[index] = " ".join(translate_batch(halves, depth + 1))
                split_events.append(hashlib.sha256(strings[index].encode()).hexdigest())
        return texts
    def pieces(text):
        # Newlines and paragraph boundaries remain exact. Sentences are never silently cut.
        output = []
        for line in re.split(r"(\n+)", text):
            if not line or line.isspace(): output.append((line, False)); continue
            for sentence in re.split(r"(?<=[.!?;])\s+(?=[A-Z\"(])", line):
                words = sentence.split(); chunk = []
                for word in words:
                    trial = " ".join(chunk + [word])
                    if chunk and len(tokenizer(trial).input_ids) > 200:
                        output.append((" ".join(chunk), True)); chunk = []
                    chunk.append(word)
                if chunk: output.append((" ".join(chunk), True))
        return output
    unit_items = [(key, value) for key, value in inputs.items()
                  if key not in existing["units"] or existing["units"][key]["source_sha256"] != hashlib.sha256(value.encode()).hexdigest()]
    work = []; segmented = {}; pending_seen = set()
    for key, value in unit_items:
        segmented[key] = pieces(value)
        for text, translatable in segmented[key]:
            if translatable and not memo.get(text) and text not in pending_seen: pending_seen.add(text); memo[text] = None; work.append(text)
    for start in range(0, len(work), args.batch_size):
        batch = work[start:start + args.batch_size]
        translated = translate_batch(batch)
        for source, target in zip(batch, translated): memo[source] = target
        if start % (args.batch_size * 10) == 0:
            print("Translated segments", min(start + len(batch), len(work)), "/", len(work), flush=True)
            segment_cache.write_text(json.dumps({k: v for k, v in memo.items() if v}, ensure_ascii=False) + "\n")
    segment_cache.write_text(json.dumps(memo, ensure_ascii=False) + "\n")
    unsafe = {}
    for key, source in unit_items:
        parts = []; fallbacks = []; invalid = None
        for text, translatable in segmented[key]:
            if not translatable: parts.append(text); continue
            target = memo[text]
            if signature(text) != signature(target):
                # Translate the prose around exact source atoms instead of inventing values.
                fragments = []; cursor = 0
                for match in ATOMS.finditer(text):
                    fragments.append((text[cursor:match.start()], True)); fragments.append((match.group(), False)); cursor = match.end()
                fragments.append((text[cursor:], True))
                translations = {}
                pending = [x.strip() for x, yes in fragments if yes and re.search(r"[A-Za-z]", x)]
                for offset in range(0, len(pending), args.batch_size):
                    batch = pending[offset:offset + args.batch_size]
                    translations.update(zip(batch, translate_batch(batch)))
                target = " ".join(translations.get(x.strip(), x) if yes else x for x, yes in fragments)
                fallbacks.append(hashlib.sha256(text.encode()).hexdigest())
                fallback_count += 1
            if signature(text) != signature(target):
                invalid = {"source_segment": text, "draft_segment": target, "missing": dict(signature(text)-signature(target)), "added": dict(signature(target)-signature(text))}
                break
            if parts and parts[-1] and not parts[-1].endswith("\n"): parts.append(" ")
            parts.append(target)
        if invalid:
            unsafe[key] = invalid
            print("Withheld unsafe draft", key, flush=True)
            continue
        target = "".join(parts)
        existing["units"][key] = {"source_sha256": hashlib.sha256(source.encode()).hexdigest(), "text": target,
                                   "translation_status": "machine_draft", "semantic_review": "pending", "human_reviews": [],
                                   "protected_atom_fallbacks": fallbacks, "method": "opus_msa_sentence_draft_with_literal_atom_guard"}
        cache_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2) + "\n")
    existing.update(schema_version="sarj-translation-drafts-v1", model="Helsinki-NLP/opus-mt-tc-big-en-ar", revision="ModelScope 88853054; exact file revisions/hashes in translation_model.json",
                    model_license="CC-BY-4.0", source_language="en", target_language=">>ara<< (MSA)", device=args.device,
                    generation={"batch_size": args.batch_size, "target_prefix": ">>ara<<", "num_beams": 4, "do_sample": False, "seed": 20261025, "max_new_tokens": 384},
                    bounded_split_source_sha256=split_events,
                    notice="Specialist OPUS English-to-Arabic drafts use the >>ara<< target label, sentence segmentation, ordinary uppercase-word case normalization and literal protected-value fallback. Direct assistant mathematics, shared policies and clinical translations are retained. Rejected NLLB/Qwen translations remain outside the active pack. Structural checks do not certify meaning; every human semantic review is pending.")
    cache_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2) + "\n")
    (ROOT / "runs/focused-bilingual-20261025/opus-unsafe-units.json").write_text(json.dumps(unsafe, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"units": len(existing["units"]), "protected_atom_fallback_segments": fallback_count, "withheld_unsafe_units": len(unsafe)}), flush=True)
    if unsafe: raise SystemExit(2)


if __name__ == "__main__": main()
