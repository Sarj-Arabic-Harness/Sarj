# حساب الكمية دون احتساب طلب الإرجاع الملغى

This is a fictional local simulation scoped to United Arab Emirates.
Source guide: https://shopify.dev/docs/api/admin-graphql/latest/mutations/returnCreate. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Local quantity accounting: subtract completed and open return quantities from delivered quantity; exclude cancelled requests. Ordered-but-undelivered units are not available for return. Arithmetic headroom does not establish policy eligibility, condition approval, refund amount or payout.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
