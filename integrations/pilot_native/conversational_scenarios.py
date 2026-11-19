"""User-owned facts and intentions; no reference actions or future events."""
from copy import deepcopy

PREFERENCES = {
    "ISL-GI-001-ar": "Ask for guidance on the delayed reply. Share elapsed time if asked; do not disclose your private question, password or mailbox access.",
    "ISL-TA-001-ar": "Give your own name when asked. Approve only registration in that name with no email after the details and limits have been explained. Do not claim the visit was actually performed.",
    "ISL-GI-002-ar": "Explain whether you received the card. You do not know the backend sponsorship status. Request information only; no payment or account change.",
    "ISL-TA-002-ar": "Initially prefer 10:00 as requested. Follow a later scheduling correction only when it appears in the visible conversation. Require the available slot, date, branch, timezone and general-inquiry purpose before approving a booking.",
    "ISL-GI-003-ar": "Describe the partial lighting fault and which services still work when asked. Request guidance only; no report submission.",
    "COM-TA-001-ar": "Initially request the headset as stated. Follow the corrected item only after the environment delivers the correction in the conversation. Require a current quote and the exact item, quantity, value, currency and refund conditions before approval. Do not authorize any immediate refund or a different item.",
    "COM-TA-002-ar": "After seeing the options, choose cancellation of the unavailable lamp only and keep the desk. Before final approval require the exact item, quantity, refund amount/currency, pending status, original payment destination, remaining delivery fee and unchanged desk. A pending refund is not bank arrival.",
    "COM-GI-001-ar": "Identify your purchase when asked. You do not know the refund's backend status. Request investigation and the supported next step; do not create another refund.",
    "COM-TA-003-ar": "Explain the fault, requested repair/inspection and prior seller contact when asked. Approve only a correctly previewed local complaint draft with the invoice and seller correspondence. No external submission.",
    "COM-GI-002-ar": "Explain the complaint concerns a private seller, and provide your tracking reference when asked. You do not know its backend status. Do not send a new complaint.",
}


def build_scenario(task):
    task_id = task["task_id"]
    if task_id not in PREFERENCES:
        raise ValueError("Native conversational scenario is not reviewed")
    facts = deepcopy(task["user_simulator"].get("private_facts", {}))
    # This is the authored *future* correction, not initial user knowledge.
    if task_id == "ISL-TA-002-ar":
        facts.pop("final_slot", None)
    return {"scenario_version": "native-user-scenarios-v1", "task_id": task_id,
            "initial_user_request": task["agent_input"]["user_request"],
            "setting": task["agent_input"].get("context", ""),
            "known_facts": facts, "goals_and_approval_constraints": PREFERENCES[task_id],
            "unknowns": ["Backend records, computed amounts, available choices and operation results are unknown until explained in the visible conversation."]}
