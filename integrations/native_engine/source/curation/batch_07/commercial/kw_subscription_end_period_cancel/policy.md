# إيقاف التجديد مع الحفاظ على الفترة المدفوعة

This is a fictional local simulation scoped to Kuwait.
Source guide: https://docs.stripe.com/billing/subscriptions/cancel. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Clarify immediate cancellation versus ending renewal after the paid period. This local tool only schedules period-end cancellation. Check pending billing; avoid general promises about all future charges. Preview the exact boundary and preserved access. Handle not_committed failures with the same operation key, then verify the scheduling flag. Scheduling now does not mean access already ended.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
