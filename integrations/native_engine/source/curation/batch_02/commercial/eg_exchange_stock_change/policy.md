# تغيّر مخزون الاستبدال قبل التنفيذ

This is a fictional local simulation scoped to Egypt.
Source guide: https://shopify.dev/docs/apps/build/orders-fulfillment/returns-apps/manage-exchanges. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Fictional Egyptian merchant: unused items with tags may request same-price exchange within 14 calendar days of delivery. This is Sarj’s store policy, not Egyptian law or a Shopify eligibility rule. Quotes reserve nothing. Stock may change; read any delivered update, offer a current alternative, then obtain fresh approval including variant, zero price difference and return-first requirement. Creating the local request reserves stock but creates no shipment and refunds no money.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
