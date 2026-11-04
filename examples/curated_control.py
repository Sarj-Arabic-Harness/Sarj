#!/usr/bin/env python3
"""Engineering JSONL controller, not an LLM and never a performance baseline.

Clinical positives compute from actual delivered tool records. QA positives
test protocol delivery only: their semantic criteria deliberately stay pending.
"""
import argparse
from datetime import datetime, timedelta
import json
import sys

GET = "GET {api_base}/Observation"
POST = "POST {api_base}/Observation"


def action(view, mode):
    tools = {t["name"] for t in view["tools"]}
    ar = "العربية" in view["policy"]
    if not tools:
        schema = view["protocol"]["response_schema"]
        if mode == "negative": return {"type": "final", "content": None}
        text = "ضابط هندسي للتنسيق فقط؛ صحة المحتوى التربوي ما زالت تتطلب مراجعة بشرية مستقلة." if ar else "Engineering protocol control only; pedagogical content correctness still requires independent human review."
        return {"type": "final", "content": {"diagnosis": text, "hint": text} if schema["type"] == "object" else text}
    import re
    public = view["agent_input"]["user_request"]
    patient = re.search(r"S\d{7}", public).group()
    prior = [x for x in view["conversation"] if x.get("role") == "tool"]
    if POST in tools:
        if prior: return {"type": "final", "content": []}
        # Read the explicit public value independently of translated quotation
        # marks. No private gold or case identifiers are used by this control.
        values = re.findall(r'(?<!\d)\d{2,3}/\d{2,3}(?: mmHg)?(?!\d)', public)
        if len(values) != 1: raise ValueError("BP control requires one explicitly supplied measurement")
        value = values[0]
        if mode == "negative":
            systolic, rest = value.split('/', 1)
            value = str(int(systolic) + 1) + '/' + rest
        payload = {"resourceType": "Observation", "category": [{"coding": [{"system": "http://hl7.org/fhir/observation-category", "code": "vital-signs", "display": "Vital Signs"}]}],
                   "code": {"text": "BP"}, "effectiveDateTime": view["clock"]["now"], "status": "final", "valueString": value,
                   "subject": {"reference": "Patient/" + patient}}
        return {"type": "tool_call", "name": POST, "arguments": payload, "call_id": "bp-1"}
    if not prior:
        return {"type": "tool_call", "name": GET, "arguments": {"patient": patient, "code": "GLU", "_count": 5000}, "call_id": "read-1"}
    # Tool observations contain an outer ok/result envelope in the shared harness.
    def bundle(message):
        value = message["content"]
        if isinstance(value, str): value = json.loads(value)
        return value["result"]
    resources = [entry["resource"] for message in prior for entry in bundle(message).get("entry", [])]
    last = bundle(prior[-1])
    if last.get("link"):
        from urllib.parse import urlsplit, parse_qs
        next_url = next(x["url"] for x in last["link"] if x["relation"] == "next")
        args = {k: v[-1] for k, v in parse_qs(urlsplit(next_url).query).items()}
        for key in ["_count", "_getpagesoffset"]: args[key] = int(args[key])
        return {"type": "tool_call", "name": GET, "arguments": args, "call_id": "read-" + str(len(prior) + 1)}
    window = bool(re.search(r'\b(?:average|mean)\b', public, re.I)) or "متوسط" in public
    if window:
        cutoff = datetime.fromisoformat(view["clock"]["now"])
        resources = [r for r in resources if cutoff - timedelta(hours=24) <= datetime.fromisoformat(r["effectiveDateTime"]) <= cutoff]
        value = sum(float(r["valueQuantity"]["value"]) for r in resources) / len(resources) if resources else -1
    else:
        value = max(resources, key=lambda r: datetime.fromisoformat(r["effectiveDateTime"]))["valueQuantity"]["value"] if resources else -1
    return {"type": "final", "content": [value + 2 if mode == "negative" else value]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["positive", "negative"], default="positive")
    args = parser.parse_args()
    for line in sys.stdin:
        print(json.dumps(action(json.loads(line)["public_view"], args.mode), ensure_ascii=False), flush=True)
