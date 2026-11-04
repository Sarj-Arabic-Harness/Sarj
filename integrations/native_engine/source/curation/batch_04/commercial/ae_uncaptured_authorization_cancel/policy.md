# إلغاء حجز بطاقة غير محصّل دون إنشاء استرداد

This is a fictional local simulation scoped to United Arab Emirates.
Source guide: https://docs.stripe.com/payments/place-a-hold-on-a-payment-method. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

A bank hold is not evidence of capture. Read both linked records and distinguish requires_capture from paid. The opening request already identifies the target. Preview cancellation of the order and uncaptured 220 AED authorization, zero new refunds/capture and uncertain bank-release timing. A local cancellation must never be reported as a completed bank refund.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
