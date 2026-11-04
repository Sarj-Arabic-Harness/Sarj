# تمييز تخفيض الفاتورة غير المدفوعة عن استرداد نقدي

This is a fictional local simulation scoped to United Arab Emirates.
Source guide: https://docs.stripe.com/invoicing/dashboard/credit-notes. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Join the credit note with the correct invoice. Values use 100 fils per AED. An invoice with amount_paid_minor zero and an adjustment applied to its balance is not evidence of a refund to the bank. Explain the remaining balance and do not invent transfers.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
