# التسليم لشحنة لا يعني اكتمال الطلب كله

This is a fictional local simulation scoped to Egypt.
Source guide: https://docs.salla.dev/shipments/details. Read it through `read_guide`.
The guide is a frozen attributed paraphrase, not a live institutional service.

## Public rules

Match parcel line IDs to ordered items and the user’s actual receipt. A delivered parcel does not mean the whole order arrived. Report absent tracking/ETA as unknown. The local store policy routes an unshipped remaining item to merchant fulfilment support; do not promise dispatch, refunds or cancellation.

Use only your authenticated account. Money is stored in integer minor units unless a contract explicitly says otherwise. Read/compute calls do not grant consent.

For a write, show the exact target, scope and material terms, then ask for approval in a new question. A selection alone is not approval. Natural singular approval is valid without requiring a literal quantity of one. A changed target or price needs a fresh preview and approval.

Use a short operation key (maximum 48 characters) and reuse it with identical arguments for a retry. Never replace real JSON null with the text "null". Tool errors report whether an operation committed. A successful local draft/reservation is not an official filing, a payment, delivery or performance of a religious service.
