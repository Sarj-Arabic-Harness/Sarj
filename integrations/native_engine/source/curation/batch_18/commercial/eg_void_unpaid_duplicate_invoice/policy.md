# إبطال فاتورة مكررة غير مدفوعة مع حفظ أثرها

This is a fictional local simulation scoped to Egypt.
Source guide: https://docs.stripe.com/invoicing/overview. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Use the duplicate_of relationship and each invoice payment state, not matching amounts alone. Preview exact unpaid target,1200EGP, preservedhistory/originalpaidinvoice and no refund. Void is a local status update, not a legal/tax cancellation approval. On not-committed error reread and retry same body/key. A fullypaid/pendinginvoice is not eligible in this local tool.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
