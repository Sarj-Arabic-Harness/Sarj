# مسودة استرداد للكمية المقبولة في الفحص فقط

This is a fictional local simulation scoped to Kuwait.
Source guide: https://shopify.dev/docs/api/admin-graphql/2026-10/mutations/returnProcess. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Synthetic merchant policy: only inspection-accepted quantities are eligible for this draft. Receipt of two units does not mean acceptance of both. KWD has 1000 fils per dinar, so 60000 fils = 60 KWD. Clarify whether to proceed with accepted quantity, preview amount/no-payment boundary and seek approval. A save error with not_committed may be retried unchanged; never duplicate drafts or override inspection.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
