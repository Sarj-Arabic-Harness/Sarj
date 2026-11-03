# Task 6 — 12,000-character budget validation

The user explicitly requested increasing Task 6’s response limit and trying again. The current hard limit is **12,000 characters per public assistant message, including the final answer**, identically for Arabic and English tool documentation. Other tasks keep their limits.

Only `protocol.limits.max_message_characters` changed in the task definition. The shared runtime, evaluator implementation, natural question, sources, tools and V1–V8 semantic criteria are unchanged. The doubled allowance provides headroom for a cited numerical audit while preserving a bound; it is not a threshold just above the observed prior outputs. The API’s 4,096-token cap still applies, alongside 90 seconds per request and 300 seconds for the task.

**26 focused tests passed**, including acceptance of 6,001 and 12,000 characters, rejection of 12,001, and a matched API mock that retains a 6,200-character answer while leaving semantic review pending. **52 authored control-condition cases passed** (26 Arabic, 26 English). Construction checks found zero errors. These are software fixtures, not actual model outputs or human approvals.

The task and validation inputs are frozen at `7519b62bcc1cae5eb64d553078feabdeb1c15c6d`. [Retained logs and verification](../../runs/government-sa-limit-validation-20261103T211723.331864Z/) · [Machine-readable validation](saudi_vat_limit_validation.json).

- [Frozen saudi-vat-software-ar-20261103T211343.642560Z](../../runs/saudi-vat-software-ar-20261103T211343.642560Z/summary.json): 26 controls; all 323 captured input hashes match the commit.
- [Frozen saudi-vat-software-en-20261103T211415.018923Z](../../runs/saudi-vat-software-en-20261103T211415.018923Z/summary.json): 26 controls; all 323 captured input hashes match the commit.

The earlier 667-test full-suite result remains historical; it was not rerun or presented as validation of this changed limit. No shared runtime/evaluation code changed. The original 59-page/1,765-line corpus still verifies against its retained bytes.

All earlier 6,000-character experiments and their recorded length failures remain unchanged. This is a prospective benchmark-protocol change with a fresh API pair, not a regrading or replacement of the old answers. Formal human review remains pending.
