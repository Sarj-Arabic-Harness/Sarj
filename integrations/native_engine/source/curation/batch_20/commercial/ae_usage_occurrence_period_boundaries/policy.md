# احتساب الاستخدام بحسب وقت حدوثه وفترة الخدمة

This is a fictional local simulation scoped to United Arab Emirates.
Source guide: https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Count an event when period_start <= occurred_at < period_end_exclusive. All timestamps use UTC. Receipt time does not assign the service period. Count each eligible supplied event once. The preview is provisional and its aggregation has not yet included all events. The local price is 2 AED per unit, with no additional fees or tax in this fixture. A computed estimate is not a final invoice or evidence of a charge.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
