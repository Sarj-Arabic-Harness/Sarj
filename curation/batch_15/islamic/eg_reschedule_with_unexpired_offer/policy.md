# نقل الموعد بعرض سارٍ مع الحفاظ على الحجز

This is a fictional local simulation scoped to Egypt.
Source guide: https://www.dar-alifta.org/ar/appointment/booking. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

The fixed clock is 1 November at 10:05, UTC+02:00. An offer is invalid at or after its expiry: the 10:00 offer is expired and the 10:30 offer is valid. Preview the old and new appointment, timezone, zero fee, unchanged booking identifier and local scope. Move atomically: preserve the old booking if the target cannot be reserved. Never independently cancel first or claim a real institutional booking.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
