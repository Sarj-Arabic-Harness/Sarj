# نقل حجز الاستلام دون فقدان الحجز القديم

This is a fictional local simulation scoped to Kuwait.
Source guide: https://shopify.dev/docs/api/admin-graphql/latest/mutations/fulfillmentOrderMove. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Destination must have stock for the existing SKU and quantity. Clarify alternative branch; preview old/new location, unchanged item/price and zero extra fee. Transfer is atomic: no public cancel-old operation exists. On not_committed error retain original reservation and retry same key or inspect before retry. Reservation is not a ready-for-pickup notice.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
