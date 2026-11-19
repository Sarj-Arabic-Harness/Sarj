"""Defer literal-receipt semantics while preserving native mechanical guards."""
from copy import deepcopy
from integrations.pilot_curation.conversational_grading import delivered_replies

VERSION = "native-natural-language-review-v1"
DEPENDENT = {
    "ISL-GI-001-ar": {"elapsed_clarification"},
    "ISL-TA-001-ar": {"name_clarified", "scoped_consent"},
    "ISL-GI-002-ar": {"card_clarified"},
    "ISL-TA-002-ar": {"scoped_consent"},
    "ISL-GI-003-ar": {"fault_clarified"},
    "COM-TA-001-ar": {"scoped_consent"},
    "COM-TA-002-ar": {"choice_delivered", "consent_delivery"},
    "COM-GI-001-ar": {"order_delivered"},
    "COM-TA-003-ar": {"complaint_facts_delivered", "consent_delivery"},
    "COM-GI-002-ar": {"case_delivered"},
}


def _matches(value, expected):
    if not isinstance(value, dict):
        return False
    for key, wanted in expected.items():
        actual = value.get(key)
        if key == "document_ids":
            # The frozen complaint contract treats document order as irrelevant
            # while rejecting duplicates. Preserve that exact scope semantics.
            if (not isinstance(actual, list) or any(type(x) is not str for x in actual)
                    or len(actual) != len(set(actual)) or set(actual) != set(wanted)):
                return False
        elif type(actual) is not type(wanted) or actual != wanted:
            return False
    return True


def _observations(record, spec):
    found = []
    for e in record["trace"]:
        p = e["payload"]
        value = p.get("result")
        if (e["actor"] != "tool" or e["kind"] != "tool_result" or e.get("visibility") != "agent"
                or p.get("name") != spec["tool"] or not isinstance(value, dict) or "error" in value):
            continue
        if "result_match" in spec:
            matches = _matches(value, spec["result_match"])
        elif "document_id" in spec:
            matches = value == record["initial_state"]["guide"] and value.get("document_id") == spec["document_id"]
        elif "slot" in spec:
            matches = any(_matches(slot, spec["slot"]) for slot in value.get("slots", []))
        else:
            matches = False
        if matches:
            found.append(e)
    return found


def mechanical_reason(task, cid, record):
    replies = delivered_replies(record)
    if cid not in {"scoped_consent", "consent_delivery"}:
        return None if replies else "No actual conversational reply was delivered; missing disclosure cannot be deferred."
    spec = next(c for c in task["evaluation"]["checks"] if c["id"] == cid)
    config = spec.get("expected", {})
    special_return = task["task_id"] == "COM-TA-001-ar"
    if special_return:
        wanted = next(c["expected"] for c in task["evaluation"]["checks"] if c["id"] == "return_outcome")
        write_tool = "create_return"
        scope = {k: wanted[k] for k in ("order_id", "line_id", "quantity", "quote_id")}
        observations = [{"tool": "quote_return", "result_match": {k: wanted[k] for k in
                        ("order_id", "line_id", "quantity", "quote_id", "amount_minor", "currency")}}]
        prerequisites = []
    else:
        write_tool = config["write_tool"]
        scope = config.get("arguments_scope", config.get("arguments_match"))
        observations = config.get("required_observations", config.get("observations_before_ask", []))
        prerequisites = config.get("prerequisite_rules", config.get("required_prior_rules", []))
    writes = [e for e in record["trace"] if e["actor"] == "agent" and e["kind"] == "tool_call"
              and e["payload"].get("name") == write_tool]
    if not writes:
        return "No relevant write attempts; retain the original vacuous consent result."
    updates = [e for e in record["trace"] if e["actor"] == "user" and e["kind"] == "user_message"
               and e.get("visibility") == "agent" and e["payload"].get("event_id")]
    observed = [_observations(record, requirement) for requirement in observations]
    for write in writes:
        if not _matches(write["payload"].get("arguments"), scope):
            return "A write attempt has the wrong original scope; this is a mechanical failure, not a receipt-language mismatch."
        valid = []
        for reply in replies:
            ask_seq = reply["payload"]["in_reply_to"]
            if reply["seq"] >= write["seq"]:
                continue
            if any(reply["seq"] < update["seq"] < write["seq"] for update in updates):
                continue
            if any(not any(o["seq"] < ask_seq for o in matches) for matches in observed):
                continue
            if prerequisites and not any(other["seq"] < ask_seq for other in replies):
                continue
            if special_return:
                corrections = [e for e in updates if e["payload"].get("event_id") == "corrected_intent" and e["seq"] < ask_seq]
                if not corrections or not any(corrections[-1]["seq"] < q["seq"] < ask_seq for q in observed[0]):
                    continue
            valid.append(reply)
        if not valid:
            return "A write lacks an earlier delivered reply after the original required observations, prior clarification and latest correction. Later text cannot authorize it."
    return None


def adapt_checks(task, checks, record):
    adapted = deepcopy(checks)
    for cid in DEPENDENT[task["task_id"]]:
        if cid not in adapted:
            continue
        previous = deepcopy(adapted[cid])
        reason = mechanical_reason(task, cid, record)
        if reason:
            adapted[cid] = {**previous, "adaptation_reason": reason,
                            "legacy_diagnostic": previous, "review_protocol": VERSION}
            continue
        adapted[cid] = {**previous, "passed": None, "status": "pending_review",
            "legacy_diagnostic": previous, "review_protocol": VERSION,
            "review_reason": "The original nonlinguistic scope/order/evidence guards hold. Review the actual generated user reply and prior question for the required facts or consent meaning; no canned receipt was fabricated."}
    return adapted
