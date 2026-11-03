# تحديد استئناف مستقبلي دون تحصيل فوري

This is a fictional local simulation scoped to Lebanon.
Source guide: https://docs.stripe.com/billing/subscriptions/pause-payment. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Ask for a date/time/timezone; never infer immediate resume. Preview the future UTC timestamp, potential resumption of collection then, unchanged active service and old invoices, and no immediate charge. The local simulation stores the schedule only; it has no real scheduler/payment processing. Existing pre-pause invoice remains open. Do not promise a particular future charge amount or successful collection.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
