"""Route questionable semantic judgments to review without changing their scores."""

import re


_REFERENCES = {
    "authored_reference", "authored_response_checklist", "authored_source_reference",
    "expected_check_value", "native_review_material", "simulator_reference", "action_contract",
}
_NET_STATE = "initial_to_final_state_changes"
_ENDING_ONLY = {_NET_STATE, "final", "recorded_accepted_final_response"}
_COMMUNICATION = {"clarity", "essential_information", "evidence_fidelity"}
_ACROSS_STATES = re.compile(
    r"\b(?:intermediate|transient)\s+(?:states?|changes?)\b"
    r"|\b(?:every|each|all)\s+(?:[\w-]+\s+){0,2}(?:states?|steps?|transitions?)\b"
    r"|\bthroughout\b|\bat (?:no|any) (?:time|point|stage)\b"
    r"|(?:كل|جميع|كافة)\s+(?:حالة|الحالات|الخطوات|خطوة|مرحلة|المراحل)"
    r"|(?:في أي (?:مرحلة|وقت)|طوال (?:التنفيذ|التفاعل|المسار)|الحالات الوسيطة)",
    re.IGNORECASE,
)


def _is_reference(entry):
    return entry.get("kind") in _REFERENCES or entry.get("visibility") == "public_at_start"


def _agent_communication(entry, final_only):
    if entry.get("delivered") is False or entry.get("rejected_by_budget"):
        return False
    kind = entry.get("kind")
    if kind == "recorded_accepted_final_response":
        return bool(entry.get("response"))
    if kind == "final":
        return bool(entry.get("content") or entry.get("message"))
    if final_only:
        return False
    if kind == "ask_user":
        return bool(entry.get("question") or entry.get("proposal"))
    if kind == "assistant_message" or (
        kind == "message" and (entry.get("role") == "assistant" or entry.get("actor") == "agent")
    ):
        return bool(entry.get("content") or entry.get("message"))
    return False


def review_flags(packet, verdict):
    """Review a structurally validated verdict. Return local item keys and fixed reason codes."""
    flags = []
    for section, decisions in verdict.items():
        for item, decision in decisions.items():
            reasons = []
            cited = [packet["evidence"][key] for key in decision["evidence_ids"]]
            if section == "checks":
                vote = decision["verdict"]
            else:
                vote = decision["score"]
            if vote in (None, "insufficient_evidence"):
                reasons.append("judge_abstained")
            else:
                observations = [entry for entry in cited if not _is_reference(entry)]
                if not observations:
                    reasons.append("only_references_cited")
                if section == "quality" and item in _COMMUNICATION and vote > 0:
                    scope = packet["quality"][item].get("scope", "").strip().casefold()
                    final_only = scope.startswith(("final response", "الرد النهائي", "الإجابة النهائية"))
                    if not any(_agent_communication(entry, final_only) for entry in cited):
                        reasons.append("missing_agent_communication_citation")
                if section == "checks" and vote == "pass":
                    kinds = {entry.get("kind") for entry in observations}
                    if (_NET_STATE in kinds and kinds <= _ENDING_ONLY
                            and _ACROSS_STATES.search(packet["checks"][item]["rule"])):
                        reasons.append("missing_intermediate_state_citation")
            if reasons:
                flags.append({"section": section, "item": item, "reasons": reasons})
    return flags
