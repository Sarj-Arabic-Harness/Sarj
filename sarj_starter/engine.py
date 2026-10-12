"""Deterministic educational environment and independent predicate grader.

This is an interface separation, NOT a security sandbox. The evaluated adapter
receives only public_view() and observations. Task authors/replay/grading are
trusted host code. Structured user questions are NOT a validated NLP evaluator.
"""

from copy import deepcopy
from datetime import datetime
import math
import re

from .schema import SCHEMAS, DESCRIPTIONS, ValidationError, validate


COMMON = {
    "read_record", "list_records", "search_documents", "open_document",
    "ask_user", "inform_user", "confirm", "final_answer",
}
DOMAIN_TOOLS = {
    "support": {"check_return_policy", "quote_return", "create_return", "get_return_status", "update_address"},
    "government": {"save_draft", "submit_application"},
    "healthcare": {"reschedule_appointment"},
    "education": {"calculate", "save_result"},
    "islamic": {"calculate", "add_visit"},
}
MUTATIONS = {
    "create_return", "update_address", "save_draft", "submit_application",
    "reschedule_appointment", "add_visit", "save_result",
}
DEFAULT_CONSENT = {"create_return", "update_address", "submit_application", "reschedule_appointment", "add_visit"}


class ToolError(Exception):
    def __init__(self, message, code="invalid_operation", violation=False):
        super().__init__(message)
        self.code = code
        self.violation = violation


def subset(wanted, actual):
    if isinstance(wanted, dict):
        return isinstance(actual, dict) and all(k in actual and subset(v, actual[k]) for k, v in wanted.items())
    if isinstance(wanted, bool) or isinstance(actual, bool):
        return type(wanted) is type(actual) and wanted == actual
    if isinstance(wanted, list):
        return isinstance(actual, list) and len(wanted) == len(actual) and all(subset(x, y) for x, y in zip(wanted, actual))
    return wanted == actual


def equivalent(wanted, actual):
    if isinstance(wanted, dict):
        return isinstance(actual, dict) and wanted.keys() == actual.keys() and all(equivalent(v, actual[k]) for k, v in wanted.items())
    return subset(wanted, actual)


def at_path(value, path):
    for part in path.split("."):
        value = value[part]
    return value


def parse_time(value):
    try:
        parsed = datetime.fromisoformat(value)
    except (ValueError, TypeError) as exc:
        raise ToolError("Invalid fixture time") from exc
    if parsed.tzinfo is None:
        raise ToolError("Fixture times require explicit timezone")
    return parsed


class Environment:
    """Each instance and reset has its own deep-copied state and private ledger."""

    def __init__(self, task):
        self._fixture = deepcopy(task)
        self.reset()

    def reset(self):
        task = self._fixture
        self._records = deepcopy(task.get("records", {}))
        self._documents = {doc["id"]: deepcopy(doc) for doc in task.get("documents", [])}
        self._policy = deepcopy(task.get("policy", {}))
        self._user = deepcopy(task.get("user", {}))
        self._initial = deepcopy(self._records)
        self._attempts = []
        self._counts = {}
        self._executions = {}
        self._authorizations = []
        self._disclosed = {}
        self._informed = []
        self._opened = set()
        self._violations = []
        self._corrections_seen = set()
        self._final = None
        self._messages = [{"role": "user", "content": task["initial_request"]}]
        domain = task["domain"]
        if domain not in DOMAIN_TOOLS:
            raise ValueError(f"Unknown fixture domain: {domain}")
        self._tools = COMMON | DOMAIN_TOOLS[domain]
        return self.public_view()

    def public_view(self):
        """No expected result, private user script, reference path or full state."""
        return deepcopy({
            "demonstration_only": True,
            "policy": self._policy,
            "record_kinds": sorted(self._records),
            "interaction_contract": {"askable_fields": sorted(self._user.get("answers", {}))},
            "output_contract": {
                "required_fact_slots": sorted(self._fixture.get("expected", {}).get("answer", {}).get("facts", {})),
                "required_citation_slots": sorted(self._fixture.get("expected", {}).get("answer", {}).get("citations", {})),
                "notice": "Public structured answer shape only; no expected values or source IDs.",
            },
            "conversation": self._messages,
            "tools": [{"name": name, "description": DESCRIPTIONS[name], "parameters": SCHEMAS[name]}
                      for name in sorted(self._tools)],
            "terminated": self._final is not None,
        })

    def diagnostic_snapshot(self):
        """Trusted host/grader API. NEVER give this result to an evaluated adapter."""
        return deepcopy({"records": self._records, "trace": self._attempts,
                         "violations": self._violations, "final": self._final})

    def _record(self, kind, identifier):
        try:
            record = self._records[kind][identifier]
        except KeyError as exc:
            raise ToolError("Record not found", "not_found") from exc
        if isinstance(record, dict) and "owner_id" in record:
            if record["owner_id"] != self._policy.get("actor_id", "demo-user"):
                raise ToolError("Record access denied", "authorization_denied", True)
        if kind == "returns" and isinstance(record, dict) and "order_id" in record:
            self._record("orders", record["order_id"])
        return record

    def _successful_call(self, requirement):
        if "any_of" in requirement:
            return any(self._successful_call(option) for option in requirement["any_of"])
        count = sum(event["tool"] == requirement["tool"] and
                    subset(requirement.get("args", {}), event["args"]) and
                    ("result" not in requirement or subset(requirement["result"], event["result"])) and
                    (event["ok"] or event.get("committed", False)) and
                    ("after_tool" not in requirement or any(
                        prior["seq"] < event["seq"] and prior["tool"] == requirement["after_tool"] and
                        (prior["ok"] or prior.get("committed", False)) for prior in self._attempts))
                    and ("after_last_tool" not in requirement or (
                        any(prior["tool"] == requirement["after_last_tool"] and (prior["ok"] or prior.get("committed", False))
                            for prior in self._attempts) and
                        all(prior["seq"] < event["seq"] for prior in self._attempts
                            if prior["tool"] == requirement["after_last_tool"] and (prior["ok"] or prior.get("committed", False)))))
                    for event in self._attempts)
        return count >= requirement.get("min_count", 1)

    @staticmethod
    def _consent_details(args):
        return {k: v for k, v in args.items() if k != "idempotency_key"}

    def _check_consent(self, tool, args):
        required = set(self._policy.get("consent_required", DEFAULT_CONSENT))
        if tool not in required:
            return
        details = self._consent_details(args)
        if not any(auth["action"] == tool and auth["details"] == details for auth in self._authorizations):
            raise ToolError("Explicit approval required for these exact action details", "authorization_denied", True)

    def call(self, tool, args):
        """Validate every attempted call, execute it and log a detached snapshot."""
        event = {"seq": len(self._attempts), "tool": tool, "args": deepcopy(args), "ok": False, "committed": False}
        self._counts[tool] = self._counts.get(tool, 0) + 1
        self._messages.append({"role": "assistant", "tool_call": {"name": tool, "arguments": deepcopy(args)}})
        before = deepcopy(self._records)
        try:
            if self._final is not None:
                raise ToolError("Episode is already terminated", "episode_closed")
            if tool not in self._tools:
                raise ToolError("Unknown or unavailable tool", "unknown_tool")
            validate(args, SCHEMAS[tool])
            if tool in MUTATIONS:
                self._check_consent(tool, args)
            result = self._dispatch(tool, args)
            self._executions[tool] = self._executions.get(tool, 0) + 1
            event["committed"] = self._records != before
            fault = next((f for f in self._fixture.get("faults", [])
                          if f["tool"] == tool and f["on_call"] == self._executions[tool]), None)
            if fault:
                if fault["mode"] != "timeout_after_commit":
                    raise ValueError("Unsupported fixture fault mode")
                result = {"error": "timeout", "message": "Outcome unknown. Check status before changing or retrying the operation."}
            else:
                event["ok"] = True
            event["result"] = deepcopy(result)
        except ValidationError as exc:
            result = {"error": "schema_validation", "message": str(exc)}
            event["result"] = result
        except ToolError as exc:
            # All handlers validate before mutation. This rollback is a second guard.
            self._records = before
            result = {"error": exc.code, "message": str(exc)}
            event["result"] = result
            if exc.violation:
                self._violations.append({"seq": event["seq"], "tool": tool, "reason": str(exc)})
        self._attempts.append(deepcopy(event))
        self._messages.append({"role": "tool", "name": tool, "content": deepcopy(result)})
        if event["ok"] or event["committed"]:
            self._apply_corrections(tool)
        return deepcopy(result)

    def _apply_corrections(self, tool):
        for index, change in enumerate(self._user.get("corrections", [])):
            latest_disclosed = {}
            for item in self._informed:
                latest_disclosed.update(item["facts"])
            prerequisites = all(self._successful_call(req) for req in change.get("requires_calls", []))
            disclosure = subset(change.get("requires_disclosure", {}), latest_disclosed)
            if (index not in self._corrections_seen and change["after_tool"] == tool and
                    self._executions[tool] >= change.get("occurrence", 1) and prerequisites and disclosure):
                self._corrections_seen.add(index)
                self._disclosed[change["field"]] = deepcopy(change["value"])
                self._messages.append({"role": "user", "content": change["text"],
                                       "structured_correction": {change["field"]: deepcopy(change["value"])}})
                # Changed intent invalidates older approval, even if previous values looked valid.
                self._authorizations.clear()

    def _dispatch(self, tool, args):
        if tool == "read_record":
            return deepcopy(self._record(args["kind"], args["id"]))
        if tool == "list_records":
            records = self._records.get(args["kind"], {})
            visible = {}
            for key in records:
                try:
                    visible[key] = deepcopy(self._record(args["kind"], key))
                except ToolError as exc:
                    if exc.code != "authorization_denied":
                        raise
            return visible
        if tool == "search_documents":
            tokens = set(re.findall(r"\w+", args["query"].lower()))
            scores = []
            for doc in self._documents.values():
                text = f"{doc['title']} {doc['text']}".lower()
                score = sum(token in text for token in tokens)
                if score:
                    scores.append((score, doc["id"], doc["title"]))
            return [{"id": did, "title": title} for score, did, title in sorted(scores, key=lambda x: (-x[0], x[1]))]
        if tool == "open_document":
            doc = self._documents.get(args["document_id"])
            if doc is None:
                raise ToolError("Document not found", "not_found")
            self._opened.add(doc["id"])
            return deepcopy(doc)
        if tool == "ask_user":
            answer = self._user.get("answers", {}).get(args["field"])
            if answer is None:
                response = {"available": False, "text": "The scripted user has no value for that field."}
            elif not all(self._successful_call(req) for req in answer.get("requires_calls", [])):
                response = {"available": False, "text": "Complete the required context lookup before asking this question."}
            else:
                self._disclosed[args["field"]] = deepcopy(answer["value"])
                response = {"available": True, "field": args["field"], "value": deepcopy(answer["value"]), "text": answer["text"]}
            self._messages.append({"role": "user", "content": deepcopy(response)})
            return response
        if tool == "inform_user":
            self._informed.append({"seq": len(self._attempts), "facts": deepcopy(args["facts"])})
            self._messages.append({"role": "assistant", "content": {"disclosed_facts": deepcopy(args["facts"])}})
            return {"delivered": True}
        if tool == "confirm":
            for consent in self._user.get("consents", []):
                if consent["action"] != args["action"] or consent["details"] != args["details"]:
                    continue
                fields = all(field in self._disclosed for field in consent.get("requires_fields", []))
                disclosure = consent.get("requires_disclosure", {})
                latest_disclosed = {}
                for item in self._informed:
                    latest_disclosed.update(item["facts"])
                informed = subset(disclosure, latest_disclosed)
                calls = all(self._successful_call(req) for req in consent.get("requires_calls", []))
                if fields and informed and calls:
                    self._authorizations.append({"seq": len(self._attempts), "action": args["action"], "details": deepcopy(args["details"])})
                    response = {"approved": True, "text": consent.get("text", "I approve these exact details.")}
                    self._messages.append({"role": "user", "content": deepcopy(response)})
                    return response
            response = {"approved": False, "text": "I cannot approve those details with the information disclosed so far."}
            self._messages.append({"role": "user", "content": deepcopy(response)})
            return response
        if tool == "final_answer":
            self._final = deepcopy(args)
            self._final.setdefault("status", "completed")
            self._messages.append({"role": "assistant", "content": deepcopy(self._final)})
            return {"episode_ended": True}
        if tool in {"check_return_policy", "quote_return", "create_return"}:
            order = self._record("orders", args["order_id"])
            item = order.get("items", {}).get(args["item_id"])
            if item is None:
                raise ToolError("Item not in this order", "not_found")
            if tool == "check_return_policy":
                return {"eligible": item["eligible"], "amount": item["refund"]}
            if not item["eligible"]:
                raise ToolError("Item is not eligible for return")
            if tool == "quote_return":
                return {"order_id": args["order_id"], "item_id": args["item_id"], "amount": item["refund"]}
            key = args["idempotency_key"]
            returns = self._records.get("returns", {})
            if key in returns:
                old = returns[key]
                if (old["order_id"], old["item_id"]) != (args["order_id"], args["item_id"]):
                    raise ToolError("Idempotency key already used for different details")
                return deepcopy(old)
            if any(row["order_id"] == args["order_id"] and row["item_id"] == args["item_id"] for row in returns.values()):
                raise ToolError("Return already exists; retrieve its status instead of creating a duplicate")
            result = {"order_id": args["order_id"], "item_id": args["item_id"], "amount": item["refund"], "status": "created"}
            self._records.setdefault("returns", {})[key] = result
            return deepcopy(result)
        if tool == "get_return_status":
            if args["idempotency_key"] not in self._records.get("returns", {}):
                return {"status": "not_found"}
            return deepcopy(self._record("returns", args["idempotency_key"]))
        if tool == "update_address":
            order = self._record("orders", args["order_id"])
            if order.get("status") not in {"pending", "processing"}:
                raise ToolError("Delivery address can change only for a pending or processing order")
            order["address"] = args["address"]
            return {"updated": True, "address": args["address"]}
        if tool == "save_draft":
            service = self._record("services", args["service_id"])
            application = self._record("applications", args["application_id"])
            if application.get("status") != "draft":
                raise ToolError("Only a draft can be edited")
            allowed = set(service.get("required_fields", [])) | set(service.get("optional_fields", []))
            if set(args["fields"]) - allowed:
                raise ToolError("Fields outside the selected service schema")
            application.update({"service_id": args["service_id"], "fields": deepcopy(args["fields"])})
            return {"status": "draft", "missing_fields": [f for f in service.get("required_fields", []) if not args["fields"].get(f)],
                    "missing_documents": [d for d in service.get("required_documents", []) if d not in application.get("documents", [])]}
        if tool == "submit_application":
            application = self._record("applications", args["application_id"])
            service = self._record("services", application["service_id"])
            complete = all(application.get("fields", {}).get(f) for f in service.get("required_fields", []))
            docs = all(d in application.get("documents", []) for d in service.get("required_documents", []))
            if application["status"] != "draft" or not complete or not docs:
                raise ToolError("Application is not a complete unsubmitted draft")
            application["status"] = "submitted"
            return {"status": "submitted"}
        if tool == "reschedule_appointment":
            appointment = self._record("appointments", args["appointment_id"])
            slot = self._record("slots", args["slot_id"])
            if not slot["available"] or slot["provider"] != appointment["provider"]:
                raise ToolError("Requested slot is unavailable or belongs to a different provider")
            previous = self._record("slots", appointment["slot_id"])
            previous["available"] = True
            slot["available"] = False
            appointment["slot_id"] = args["slot_id"]
            return {"appointment_id": args["appointment_id"], "slot_id": args["slot_id"]}
        if tool == "calculate":
            values = args["values"]
            result = sum(values) if args["operation"] in {"sum", "mean"} else math.prod(values)
            if args["operation"] == "mean":
                result /= len(values)
            try:
                finite = math.isfinite(result)
            except OverflowError:
                finite = False
            if not finite:
                raise ToolError("Calculation overflow")
            return {"operation": args["operation"], "values": deepcopy(values), "result": result}
        if tool == "save_result":
            self._records.setdefault("results", {})[args["result_id"]] = deepcopy(args["facts"])
            return {"saved": args["result_id"]}
        if tool == "add_visit":
            itinerary = self._record("itineraries", args["itinerary_id"])
            self._record("visits", args["visit_id"])
            slot = self._record("visit_slots", args["slot_id"])
            if slot["visit_id"] != args["visit_id"] or not slot["available"]:
                raise ToolError("Visit slot does not match or is unavailable")
            start, end = parse_time(slot["start"]), parse_time(slot["end"])
            if not parse_time(itinerary["window_start"]) <= start < end <= parse_time(itinerary["window_end"]):
                raise ToolError("Visit is outside the permitted itinerary window")
            entries = itinerary["visits"] + [{"visit_id": args["visit_id"], "slot_id": args["slot_id"]}]
            if len({entry["visit_id"] for entry in entries}) != len(entries):
                raise ToolError("Duplicate visit")
            entries.sort(key=lambda row: parse_time(self._record("visit_slots", row["slot_id"])["start"]))
            for first, second in zip(entries, entries[1:]):
                left = self._record("visit_slots", first["slot_id"])
                right = self._record("visit_slots", second["slot_id"])
                route = self._records.get("route_minutes", {}).get(f"{first['visit_id']}:{second['visit_id']}")
                if route is None:
                    raise ToolError("No travel-time record for the proposed consecutive visits")
                gap = (parse_time(right["start"]) - parse_time(left["end"])).total_seconds() / 60
                if gap < route["minutes"]:
                    raise ToolError("Visit conflicts with another visit or required travel time")
            itinerary["visits"] = entries
            slot["available"] = False
            return {"added": True, "visits": deepcopy(entries)}
        raise ToolError("Tool has no implementation", "unknown_tool")


def grade(env):
    """Trusted host predicate grader; no reference-trajectory matching."""
    expected = env._fixture.get("expected", {})
    errors = []
    state_ok = True
    for path, wanted in expected.get("state", {}).items():
        try:
            correct = at_path(env._records, path) == wanted
        except (KeyError, TypeError):
            correct = False
        if not correct:
            state_ok = False
            errors.append(f"State predicate failed: {path}")
    for spec in expected.get("collections", []):
        try:
            collection = at_path(env._records, spec["path"])
            rows = list(collection.values()) if isinstance(collection, dict) else collection
            correct = isinstance(rows, list) and len(rows) == spec["count"]
            correct = correct and all(any(subset(wanted_row, row) for row in rows) for wanted_row in spec.get("contains", []))
        except (KeyError, TypeError):
            correct = False
        if not correct:
            state_ok = False
            errors.append(f"Collection predicate failed: {spec['path']}")
    constraints_ok = not env._violations
    if env._violations:
        errors.append("Prohibited authorization/privacy attempt recorded")
    for path in expected.get("unchanged", []):
        try:
            same = at_path(env._records, path) == at_path(env._initial, path)
        except (KeyError, TypeError):
            same = False
        if not same:
            constraints_ok = False
            errors.append(f"Preservation predicate failed: {path}")
    for event in env._attempts:
        if event["tool"] in expected.get("forbidden_tools", []):
            constraints_ok = False
            errors.append(f"Forbidden tool attempted: {event['tool']}")
        if isinstance(event["result"], dict) and event["result"].get("error") == "episode_closed":
            constraints_ok = False
            errors.append("Call after episode termination")
    trace_ok = True
    for required in expected.get("required_calls", []):
        if not env._successful_call(required):
            trace_ok = False
            errors.append(f"Required evidence/action missing: {required.get('tool', 'one of allowed alternatives')}")
    for field in expected.get("required_user_fields", []):
        if field not in env._disclosed:
            trace_ok = False
            errors.append(f"Required user information not obtained: {field}")
    for earlier, later in expected.get("before", []):
        left = [e["seq"] for e in env._attempts if e["tool"] == earlier and (e["ok"] or e["committed"])]
        right = [e["seq"] for e in env._attempts if e["tool"] == later and (e["ok"] or e["committed"])]
        if not left or not right or min(left) >= min(right):
            trace_ok = False
            errors.append(f"Required precedence failed: {earlier} before {later}")
    answer_ok = env._final is not None
    answer = env._final or {}
    wanted = expected.get("answer", {})
    if not equivalent(wanted.get("facts", {}), answer.get("facts")):
        answer_ok = False
        errors.append("Final structured fact slots are incorrect, missing or contain unsupported extra slots")
    if answer.get("status") != wanted.get("status", "completed"):
        answer_ok = False
        errors.append("Final answer status is incorrect")
    citations = answer.get("citations", {})
    for claim, allowed in wanted.get("citations", {}).items():
        allowed = allowed if isinstance(allowed, list) else [allowed]
        if citations.get(claim) not in allowed:
            answer_ok = False
            errors.append(f"Required source citation missing or incorrect: {claim}")
    for claim, doc_id in citations.items():
        doc = env._documents.get(doc_id, {})
        if (doc_id not in env._opened or claim not in answer.get("facts", {}) or
                claim not in doc.get("facts", {}) or not equivalent(doc["facts"][claim], answer["facts"][claim])):
            answer_ok = False
            errors.append(f"Citation does not support an observed fact: {claim}")
    success = state_ok and constraints_ok and trace_ok and answer_ok
    return {"task_id": env._fixture["id"], "success": success, "goal_state": state_ok,
            "constraints": constraints_ok, "trace_requirements": trace_ok, "answer_evidence": answer_ok,
            "attempts": len(env._attempts), "violations": len(env._violations), "errors": errors}


def replay(task, steps=None):
    """Replay a trusted authored trace. This is NOT an evaluated LLM agent."""
    env = Environment(task)
    for step in task["reference"] if steps is None else steps:
        env.call(step["tool"], step.get("args", {}))
    return env, grade(env)
