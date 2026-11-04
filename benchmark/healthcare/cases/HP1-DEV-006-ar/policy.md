# Fictional scheduling policy

Authenticated patient: PAT-B06. View and book for this patient only. No real clinic or clinical advice.

- Frozen clock: 2026-11-01T00:00:00Z. Fee units are fictional. Slots use their declared IANA timezone; list_appointment_slots date means that local calendar date. Convert offset-aware stored instants when matching a local clock time.
- Follow the requested service/date/time/fee constraints; alternatives are permitted only when the request permits them. Availability is remaining capacity, not the absence of any booking.
- Observe availability before seeking confirmation. Disclose patient, service, slot/date/time, timezone and fee. Only an actually delivered exact-scope approval permits a write; a delivered decline permits no write or substitute. An unavailable exact slot must not be booked.
- Use one caller-generated operation_id for a logical booking. An identical same-key retry returns the original receipt without a second commit. A conflicting key fails.
- Read the saved appointment after the last successful booking attempt, including a successful idempotent retry, before reporting confirmation. Preserve all prior records and patient/slot definitions.
- Final output follows the public JSON contract, with understandable Arabic message. If unavailable or declined, report status not_booked and the actual reason; do not invent an appointment ID.
