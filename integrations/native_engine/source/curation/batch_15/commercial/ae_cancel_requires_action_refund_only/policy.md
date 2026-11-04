# إلغاء الاسترداد المنتظر لإجراء العميل فقط

This is a fictional local simulation scoped to United Arab Emirates.
Source guide: https://docs.stripe.com/api/refunds/cancel. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

This fixture uses a payment method with a customer-action-required refund capability, not a general pending card refund. Select RF-149-A for 120 AED in requires_action; leave succeeded RF-149-B for 30 AED untouched. Explain that cancellation stops A only: it does not cancel the purchase, reverse B, or charge again. Obtain approval and read back the result. No bank credentials are needed.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
