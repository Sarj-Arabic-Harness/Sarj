# إلغاء الموعد وتذكيره المرتبط مع حفظ الملاحظات

This is a fictional local simulation scoped to Egypt.
Source guide: https://www.dar-alifta.org/ar/appointment/booking. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Identify the reminder by appointment_id and origin=appointment_system, not similar text or time. Preview cancellation of both exact records and preserve manual notes and unrelated reminders. Obtain approval, then cancel both statuses atomically without deleting their records. This changes the local planner only; it does not cancel a live Dar al-Ifta booking.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
