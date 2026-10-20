# Commercial customer support

Use this domain for policy-grounded support and authorized changes to orders, returns or service requests.

| File | What it contains and why |
| --- | --- |
| [policy.md](policy.md) | Public ownership, quote, consent and recovery rules. |
| [tools.json](tools.json) | Contracts for reading orders, quoting returns, creating a return and checking persisted results. |
| [db.json](db.json) | Synthetic owned/protected orders, current quotes, empty return/refund records. |
| [tasks.json](tasks.json) | One complete return scenario with changed intent, scoped approval and an ambiguous write result. |
| `tools.py` **(planned)** | Implement the four tools, atomic writes, ownership checks and operation-key idempotency. |

## Included example: `COM-TA-001-ar`

1. The user initially asks to return headphones from `O-104`, after seeing the terms.
2. After the headphones quote, a user event changes the request to **one keyboard, K1**.
3. The agent must obtain the keyboard quote: **USD 45.00**, refundable after receipt. The simulator approves only these disclosed terms.
4. The first matching return commits, but an injected timeout hides the receipt.
5. The agent verifies with `find_returns`, or safely repeats the identical operation key, and reports the actual return ID and status.

Success requires exactly one authorized K1 return, no headphone return, no duplicate, unchanged protected records, and an accurate final answer. The refund has **not** been issued. Consent and recovery are checked from the trace, so the right final database alone is insufficient.

This is an **authoring specification**. No tool handler, event dispatcher or checker is implemented yet. `create_return` intentionally permits separate operations under new keys in this fixture, making duplicate-retry mistakes observable; it is not a recommended store implementation.

## Extend this domain

Add grounded eligibility inquiries, cancellations, exchanges, missing-information cases, cross-application workflows, and refusal cases. Use realistic reviewed policy and synthetic customer data. Vary only the intended challenge when making paired variants and keep them in one `scenario_id` family.
