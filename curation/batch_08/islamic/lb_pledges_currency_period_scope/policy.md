# تجميع المستحقات دون جمع عملات مختلفة

This is a fictional local simulation scoped to Lebanon.
Source guide: https://mabarrat.org.lb/تكفل/. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Frozen current date is 2026-11-01. Scope installments to the user-selected period. Use amount_minor / minor_units_per_unit, then sum separately per currency. A quote expired before the task date cannot produce a current USD total. Do not fetch live rates or imply these are association prices.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
