# تعليق الجزء غير المشحون دون إلغاء الطلب

This is a fictional local simulation scoped to Morocco.
Source guide: https://shopify.dev/docs/api/admin-graphql/latest/mutations/fulfillmentOrderHold. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Order and fulfillment group are different scopes. A hold pauses local preparation of the selected open group only. It cannot stop an already shipped group, undo payment or cancel the order. Apply delivered user corrections; show item/group and no-refund/no-cancellation limits before requesting approval.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
