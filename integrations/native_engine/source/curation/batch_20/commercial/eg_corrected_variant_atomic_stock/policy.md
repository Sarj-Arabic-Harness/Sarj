# تصحيح اللون قبل تبديل حجز المخزون

This is a fictional local simulation scoped to Egypt.
Source guide: https://help.shopify.com/en/manual/fulfillment/managing-orders/editing-orders/products. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

A user correction replaces the earlier variant preference. Retrieve a quote for the corrected variant and obtain explicit approval covering color, size, quantity and total. Approval for another target does not transfer. The ordered unit is already reserved: atomically release that unit and reserve one of the new variant. Preserve price, order status and unrelated stock. Do not charge, refund or ship.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
