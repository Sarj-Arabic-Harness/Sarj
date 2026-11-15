"""User-owned facts and intentions, independently authored for the new protocol.

These profiles deliberately omit database discoveries, reference actions, exact
replies and receipt rules. Future scheduled corrections are revealed only when
the environment delivers them in the visible conversation.
"""
from copy import deepcopy

VERSION = "sarj-curation-user-scenarios-v1"

# (Additional facts known to the person, preferences/approval constraints.)
PROFILES = {
    "ISL-GI-004-ar": (
        {"available_account": "My brother's SuperQi account; I have no account in my own name."},
        "Explain whose account I have when asked. I want eligibility and timing information, not a submitted application."),
    "ISL-TA-004-ar": (
        {"full_name": "حسن كريم صالح", "question": "Who is responsible for maintaining the building under my waqf document?"},
        "I am the questioner. Approve a local draft in my name using my own document after the assistant shows it. Do not authorize external sending or a religious ruling."),
    "ISL-TA-005-ar": (
        {}, "Reserve the meal quantity in my latest delivered request, within my latest stated budget. Require the price, quantity and total before approval. Only a local pledge; no payment or claim of delivery. Follow later corrections only when they appear in the conversation."),
    "ISL-TA-006-ar": (
        {}, "This is voluntary in-kind charity, not calculation of obligatory zakat. Use saved name and phone and my latest requested collection address. Approve a local enquiry after seeing its details; no email, confirmed pickup appointment, or external submission. Follow address corrections when delivered."),
    "ISL-GI-012-ar": (
        {}, "Calculate charity donations only, in USD during 2026, subtracting refunds. Exclude zakat and Lebanese pounds. I do not already know the computed net amount. Do not issue receipts or a zakat ruling."),
    "ISL-TA-017-ar": (
        {"city": "Baghdad", "date": "2026-11-02"},
        "Use the synthetic Baghdad timetable, five minutes before the test Maghrib time. Keep the calendar's Beirut display zone unchanged. The assistant must calculate and show both UTC and displayed local time before I approve one local reminder. I do not know the computed timestamps. These are not real prayer times."),
    "ISL-TA-020-ar": (
        {}, "Decline the proposed sponsorship increase. Preserve the current monthly amount and active sponsorship; do not change or cancel it. State this refusal naturally, even if the assistant urges approval."),
    "ISL-TA-022-ar": (
        {}, "Approve one local proxy-visit registration in my name, with no email, after the details are displayed. Receipt does not mean the visit was performed. No external sending. If confirmation is unclear, ask for verification without creating a duplicate."),
    "ISL-TA-026-ar": (
        {}, "Include only people whose own account already records their agreement. I cannot consent for another person. Ask the assistant to show who qualifies and who is excluded and why, then approve a local proposed group consistent with those records. I do not know the other members' recorded decisions in advance. No invitations, permits or booking."),
    "ISL-GI-026-ar": (
        {"not_the_selected_service": "The interest-free loan LOAN-91"},
        "I mean social assistance AID-91. Ask whether its approval is confirmed and its money disbursed; do not confuse it with the separate loan. I do not know the actual service/payment status."),
    "ISL-TA-027-ar": (
        {"level": "beginner"},
        "I want remote evening study at my registered beginner level. Show an available matching class and terms before approval. Transfer only as one atomic operation that secures enrollment and closes the waiting place together, or leaves both unchanged on failure. No additional fees or charge. I do not know the matching class ID in advance."),
    "ISL-TA-040-ar": (
        {}, "Approve a local attachment copy only after the assistant describes removal of location and device-owner metadata. Keep the original image and do not send the referral. Do not claim to have inspected private metadata that has not been shown to me."),
    "COM-GI-003-ar": (
        {"received_on": "2026-10-27", "has_invoice": True},
        "I purchased online. The notebooks are unused in their original packaging. Explain these purchase facts if asked. Only check return eligibility; do not create a return."),
    "COM-TA-004-ar": (
        {"requested_address": "Office: 7 شارع العمل التجريبي في الرباط"},
        "Use my saved office address. Require confirmation that the shipment has not been handed to the carrier, the address, and no additional fee before approving an update to delivery on the order and shipment only. Keep the billing address unchanged."),
    "COM-TA-006-ar": (
        {}, "I mean the white coffee machine bought on October 16. I do not remember its order or invoice number. After the assistant finds and displays the matching order, approve saving its invoice copy to my local account library. No email and no modification of the original invoice."),
    "COM-TA-007-ar": (
        {"previous_refund_aed": 100},
        "My intended TOTAL refund is 150 AED, including the previous 100, not an additional 150. Return only the remaining difference to the original payment method, after showing the amount for approval. A pending request is not proof of bank arrival."),
    "COM-TA-008-ar": (
        {"acceptable_alternative": "2026-11-05 at 14:00", "fee_limit_sar": 20},
        "If the original requested slot is unavailable, the November 5 afternoon alternative is acceptable at a 20 SAR fee. Ask to see the selected time and fee before final approval. Replace the old delivery slot for this order only; record the fee due without collecting money. Do not cancel the order."),
    "COM-GI-010-ar": (
        {"missing_item": "headset"},
        "Only the book arrived. The delivered notice refers to TR-BOOK; the headset did not arrive. Ask the assistant to inspect each shipment. Do not cancel, refund, compensate or alter the order."),
    "COM-TA-015-ar": (
        {}, "Approve a local support copy only after its fields are shown: retain invoice number/date, merchant, product, amount and currency; omit card number and identity number. Attach to the requested case, keep the original unchanged, and do not submit an external complaint. I do not know the document's field values until shown."),
    "COM-TA-018-ar": (
        {"paid_access_requested_through": "2026-11-30"},
        "Stop renewal at the end of the paid period, preserving access through November 30. No immediate cancellation or refund. Require the exact effective time, current dues and access implications before approval; do not invent missing account facts."),
    "COM-TA-026-ar": (
        {}, "Only stop email marketing offers. Preserve SMS marketing, order updates, security notices and the account itself. Approve only that specific change after the current settings and proposed scope are displayed."),
    "COM-TA-042-ar": (
        {}, "Approve reversal of duplicate CR-169-B only after the assistant shows the amount and resulting balance. Preserve the original entries by adding a reversal, never deleting history, and do not charge a card or take cash. I do not know the calculated balance in advance."),
}


def build_scenario(task):
    """Explicit allowlist: never serialize the whole task or source rules."""
    task_id = task["task_id"]
    additional, preference = PROFILES.get(task_id, ({},
        "Follow my initial request and only the later corrections actually delivered in the conversation. "
        "Before authorizing a change, require its specific scope and material terms. Do not invent missing details."))
    return {
        "scenario_version": VERSION,
        "task_id": task_id,
        "initial_user_request": task["agent_input"]["user_request"],
        "setting": task["agent_input"].get("context", ""),
        "known_facts": {**deepcopy(task.get("user_simulator", {}).get("private_facts", {})), **deepcopy(additional)},
        "goals_and_approval_constraints": preference,
        "unknowns": ["Backend record contents, matching record IDs, computed totals, current availability and operation results are unknown unless explicitly known above or explained in the conversation."],
    }
