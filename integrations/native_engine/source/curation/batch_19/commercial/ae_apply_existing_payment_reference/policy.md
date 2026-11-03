# تخصيص دفعة موجودة دون خصم جديد

This is a fictional local simulation scoped to United Arab Emirates.
Source guide: https://docs.stripe.com/invoicing/apply-payments. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Match the existing payment reference, not amount alone. For this local task apply the whole150AED payment to the exact referenced own invoice only when currencies and outstanding amount match. Preview payment/invoice/amount/no-new-charge and obtain consent. A not_committed error needs rechecking before retry with identical key and arguments. Verify both resulting records; preserve invoiceA and the received amount.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
