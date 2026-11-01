# إلغاء الطلب المكرر مع استعادة آمنة بعد خطأ

This is a fictional local simulation scoped to Saudi Arabia.
Source guide: https://shopify.dev/docs/api/admin-graphql/latest/mutations/orderCancel. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Do not infer which duplicate to cancel from timestamp or payment alone: ask. This tool only cancels unpaid, unfulfilled COD orders without reserved stock/active returns. Preview and approve exact order/zero fee/no refund. For a delivered not_committed error, retry same operation key and arguments; never claim success before a successful result and readback. Do not cancel the original paid order.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
