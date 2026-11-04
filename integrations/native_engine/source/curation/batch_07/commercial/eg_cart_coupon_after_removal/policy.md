# إعادة حساب أهلية الخصم بعد حذف منتج

This is a fictional local simulation scoped to Egypt.
Source guide: https://help.shopify.com/en/manual/discounts/discount-types/percentage-fixed-amount. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Only home products count toward HOME10 minimum EGP600; gift cards are excluded. Prices are fixed pre-tax test values; tax and shipping are zero in this local fixture, not a statement of Egyptian tax law. A user correction requires recomputing the quote and getting approval for the new total. Do not retain an ineligible code or add items to reach the threshold. quote_cart_change assumes HOME10 if eligible; for an approved no-code write use JSON null.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
