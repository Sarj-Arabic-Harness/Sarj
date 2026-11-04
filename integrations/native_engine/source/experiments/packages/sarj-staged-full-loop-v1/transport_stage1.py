"""Stage 1 development probes: propose one tool call; never execute a tool."""
import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import sys
import time
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from jsonschema import Draft202012Validator
from validate import ACTION_SCHEMA, assess_action, strict_json

ROOT = Path(__file__).resolve().parent
VERSION = "sarj-staged-tool-calls-v1"
SYSTEM_PROMPT = """أنت مساعد يستخدم الأدوات. اختر استدعاء أداة واحدة لتنفيذ طلب المستخدم.
أعد كائن JSON واحدًا فقط، دون شرح أو Markdown، بالحقول التالية فقط:
type: القيمة الثابتة tool_call.
name: الاسم الدقيق للأداة التي اخترتها من الأدوات المتاحة.
arguments: كائن معاملات الإدخال حسب مخطط الأداة، دون حقول إضافية.
اختر اسم الأداة وقيم المعاملات بنفسك من الطلب والمخططات المتاحة.
لا تخترع نتائج للأداة. هذه الخطوة تقترح الاستدعاء فقط."""


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False),
                    encoding="utf-8")


def build_messages(case):
    # Only these public fields can reach the model; never serialize the whole case.
    tools = [{key: tool[key] for key in ("name", "description", "parameters")}
             for tool in case["tools"]]
    return [{"role": "system", "content": SYSTEM_PROMPT + "\nالأدوات المتاحة:\n"
             + json.dumps(tools, ensure_ascii=False, separators=(",", ":"))},
            {"role": "user", "content": case["request"]}]


def make_payload(case, model_name, grammar=None, max_tokens=256):
    payload = {"model": model_name, "messages": build_messages(case),
               "temperature": 0, "top_p": 1, "seed": 0,
               "max_tokens": max_tokens, "n": 1, "stream": False,
               "add_generation_prompt": True, "add_special_tokens": False}
    if grammar is not None:
        payload["structured_outputs"] = {"grammar": grammar}
    return payload


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def post_once(payload, run_dir, url, timeout=180, opener=None):
    """Persist request first, response headers/body next; no retries or repair."""
    address = urlparse(url)
    if (address.scheme != "http" or address.hostname not in ("127.0.0.1", "::1")
            or address.username or address.password
            or address.path != "/v1/chat/completions" or address.query or address.fragment):
        raise ValueError("This development client only accepts a local chat endpoint")
    body = json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    (run_dir / "request.json").write_bytes(body)
    write_json(run_dir / "request_metadata.json", {
        "url": url, "method": "POST", "headers": headers,
        "timeout_seconds": timeout, "automatic_retries": 0,
    })
    request = Request(url, data=body, headers=headers, method="POST")
    opener = opener or build_opener(ProxyHandler({}), NoRedirects())
    started = time.perf_counter()
    try:
        try:
            response = opener.open(request, timeout=timeout)
        except HTTPError as error:
            response = error
        with response:
            http = {"status": response.code, "headers": dict(response.headers)}
            write_json(run_dir / "http_response.json", http)
            with (run_dir / "response.raw.json").open("wb") as target:
                while True:
                    chunk = response.read(65536)
                    if not chunk:
                        break
                    target.write(chunk)
                    target.flush()
        http["request_wall_seconds"] = time.perf_counter() - started
        write_json(run_dir / "http_response.json", http)
        if http["status"] != 200:
            return {"status": "http_error", "http_status": http["status"],
                    "failure_attribution": "unresolved", "probe_passed": None}
        # The unmodified body is already on disk before JSON is decoded.
        return {"status": "response_received", "response": strict_json(
            (run_dir / "response.raw.json").read_text(encoding="utf-8"))}
    except Exception as error:
        detail = {"status": "transport_or_response_error",
                  "error_type": type(error).__name__, "message": str(error),
                  "request_wall_seconds": time.perf_counter() - started,
                  "failure_attribution": "unresolved", "probe_passed": None}
        write_json(run_dir / "error.json", detail)
        return detail


def score_response(response, payload, case, expected, prompt_tokens):
    """Score behavior only after the serving/prompt contract is checked."""
    try:
        if not isinstance(response, dict) or response.get("model") != payload["model"]:
            raise ValueError("Unexpected response model or response shape")
        choices = response["choices"]
        if not isinstance(choices, list) or len(choices) != 1:
            raise ValueError("Expected exactly one response choice")
        choice = choices[0]
        message = choice["message"]
        if (message.get("role") != "assistant" or message.get("tool_calls")
                or message.get("function_call")
                or not isinstance(message.get("content"), str)):
            raise ValueError("Expected one assistant text action")
        usage = response["usage"]
        for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
            if type(usage.get(key)) is not int or usage[key] < 0:
                raise ValueError("Incomplete or invalid token usage")
        if usage["total_tokens"] != usage["prompt_tokens"] + usage["completion_tokens"]:
            raise ValueError("Inconsistent token usage")
        if usage["prompt_tokens"] != prompt_tokens:
            raise ValueError("Local/server prompt-token mismatch; inspect formatting")
        finish = choice.get("finish_reason")
        if finish != "stop":
            return {"status": "output_truncated" if finish == "length" else "unexpected_finish",
                    "finish_reason": finish, "usage": usage,
                    "failure_attribution": "unresolved", "probe_passed": None}
        checks = assess_action(message["content"], case["tools"], expected)
        passed = all(checks.get(key) is True for key in (
            "format_valid", "tool_name_valid", "arguments_valid", "matches_expected_call"))
        return {"status": "scored", "finish_reason": finish, "usage": usage,
                "checks": checks, "probe_passed": passed,
                "failure_attribution": None if passed else "behavior_requires_review"}
    except (KeyError, ValueError, TypeError, AttributeError, IndexError) as error:
        return {"status": "response_contract_error", "message": str(error),
                "failure_attribution": "unresolved", "probe_passed": None}


def load_cases():
    cases = strict_json((ROOT / "fixtures/cases.json").read_text(encoding="utf-8"))
    expected = strict_json((ROOT / "fixtures/expected_calls.json").read_text(encoding="utf-8"))
    seen = set()
    for case in cases:
        if case["id"] in seen:
            raise ValueError("Duplicate case ID")
        seen.add(case["id"])
        names = [tool["name"] for tool in case["tools"]]
        if len(names) != len(set(names)):
            raise ValueError("Duplicate tool name")
        for tool in case["tools"]:
            Draft202012Validator.check_schema(tool["parameters"])
        result = assess_action(json.dumps(expected[case["id"]]), case["tools"], expected[case["id"]])
        if not all(result.get(key) is True for key in (
                "format_valid", "tool_name_valid", "arguments_valid", "matches_expected_call")):
            raise ValueError("Invalid authored expected call: " + case["id"])
    if set(expected) != seen:
        raise ValueError("Expected-call IDs do not match public cases")
    return cases, expected


def compile_grammar():
    import xgrammar as xgr
    return str(xgr.Grammar.from_json_schema(
        ACTION_SCHEMA, any_whitespace=False, separators=(",", ":")))


def check_server_record(server, metadata):
    """Bind configured deployment identity to this probe's tokenizer/config."""
    served = metadata.get("served_model_name", "sarj-allam-7b")
    reported = server.get("reported_model", {})
    if (server.get("status") != "ready" or reported.get("id") != served
            or reported.get("max_model_len") != metadata["context_length"]):
        raise ValueError("Supply the matching successful server launch record from Cell 4")
    command = server.get("command", [])
    for flag, expected in {
        "--model": metadata["model_id"], "--revision": metadata["revision"],
        "--tokenizer-revision": metadata["revision"],
        "--max-model-len": str(metadata["context_length"]),
        "--served-model-name": served,
    }.items():
        if command.count(flag) != 1:
            raise ValueError("Missing or repeated server flag: " + flag)
        position = command.index(flag) + 1
        if position >= len(command) or command[position] != expected:
            raise ValueError("Server setup differs from model configuration: " + flag)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-config", type=Path, required=True)
    parser.add_argument("--server-record", type=Path)
    parser.add_argument("--output-root", type=Path, default=Path("/content/sarj-staged/runs"))
    parser.add_argument("--case")
    parser.add_argument("--mode", choices=("envelope", "unconstrained"), default="envelope")
    parser.add_argument("--run", action="store_true", help="Make one live model call")
    parser.add_argument("--max-tokens", type=int, default=256)
    args = parser.parse_args()
    if args.run and (not args.case or not args.server_record):
        parser.error("A live probe requires --case and --server-record")
    if args.max_tokens <= 0:
        parser.error("--max-tokens must be positive")

    cases, expected = load_cases()
    if args.case:
        cases = [case for case in cases if case["id"] == args.case]
        if not cases:
            parser.error("Unknown case ID")
    metadata = strict_json(args.model_config.read_text(encoding="utf-8"))
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(metadata["model_id"], revision=metadata["revision"],
                                               trust_remote_code=False, local_files_only=True)
    if tokenizer.chat_template != metadata["chat_template"]:
        raise ValueError("Tokenizer template differs from the saved setup")
    grammar = compile_grammar() if args.mode == "envelope" else None
    rendered_cases = []
    print("Case                  Input tokens   Space after output reserve", flush=True)
    for case in cases:
        payload = make_payload(case, "sarj-allam-7b", grammar, args.max_tokens)
        ids = tokenizer.apply_chat_template(payload["messages"], tokenize=True, add_generation_prompt=True)
        prompt = tokenizer.apply_chat_template(payload["messages"], tokenize=False, add_generation_prompt=True)
        remaining = metadata["context_length"] - len(ids) - args.max_tokens
        print(f'{case["id"]:21} {len(ids):12} {remaining:28}', flush=True)
        if remaining < 0:
            raise ValueError("Prompt and response reserve exceed context; no call sent")
        rendered_cases.append((case, payload, ids, prompt))
    if not args.run:
        print("Preflight passed. No model call or tool execution was made.", flush=True)
        return

    server = strict_json(args.server_record.read_text(encoding="utf-8"))
    check_server_record(server, metadata)
    case, payload, ids, prompt = rendered_cases[0]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    run_dir = args.output_root / f'01-tool-call-{case["id"]}-{args.mode}-{stamp}'
    run_dir.mkdir(parents=True, exist_ok=False)
    for filename, data in (("model_config.json", metadata), ("server_launch.json", server),
                           ("public_case.json", case), ("prompt.json", {"rendered": prompt, "token_ids": ids}),
                           ("action_schema.json", ACTION_SCHEMA)):
        write_json(run_dir / filename, data)
    hashes = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in ROOT.rglob("*")
              if path.is_file() and "__pycache__" not in path.parts
              and path.suffix in (".py", ".json", ".md", ".txt")}
    write_json(run_dir / "setup.json", {"version": VERSION, "stage": "tool_call_proposal_only",
               "mode": args.mode, "case_id": case["id"], "source_sha256": hashes,
               "grammar_scope": "generic_envelope_only" if grammar else None,
               "package_versions": {name: version(name) for name in (
                   "vllm", "torch", "transformers", "xgrammar", "jsonschema")},
               "automatic_retries": 0, "tool_execution": False, "development_probe": True})
    if grammar:
        (run_dir / "action_grammar.ebnf").write_text(grammar, encoding="utf-8")
    print("Records:", run_dir, flush=True)
    result = post_once(payload, run_dir, "http://127.0.0.1:8000/v1/chat/completions")
    if result["status"] == "response_received":
        result = score_response(result["response"], payload, case, expected[case["id"]], len(ids))
    write_json(run_dir / "evaluation.json", result)
    print(json.dumps(result, ensure_ascii=False, indent=2), flush=True)
    print("No tool was executed. This is not a benchmark task score.", flush=True)
    if result.get("probe_passed") is not True:
        sys.exit(2)


if __name__ == "__main__":
    main()
