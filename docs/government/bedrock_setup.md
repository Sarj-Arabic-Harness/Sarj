# Bedrock integration and account-access check

Historical Sonnet 5.5 check. The subsequent authorized alternative,
[Sonnet 4.6, worked](bedrock_task22_live_pilot_01.md); the original denial below
has not been overwritten or relabelled.

Recorded 6 November 2026. Adapter source commit:
`ab34739` (`government-domain`).

The published environment has the Bedrock key binding, region `us-east-1`,
catalog model ID `anthropic.claude-sonnet-5-5`, and required AWS network hosts.
The model's catalog ID is not an invocation profile: AWS metadata confirmed
`INFERENCE_PROFILE` support and listed `us.anthropic.claude-sonnet-5-5` and
`global.anthropic.claude-sonnet-5-5`. The connection test explicitly used the US
profile. No model substitution occurred, and no key value was saved.

The adapter and existing OpenAI/walkthrough regression checks passed **43 tests**
(14 Bedrock tests and 29 existing tests). Construction validation passed with
zero errors, and `git diff --check` passed. These are software checks, not model
performance or human semantic review. The full repository suite was not rerun
for this provider integration.

## Actual AWS result

The initial connection request and one explicit diagnostic request were each
capped at 64 output tokens, with a 60-second timeout. Both returned HTTP **403**,
`AccessDeniedException`. There were no automatic retries, successful inference
responses, or benchmark episodes. No provider usage was returned; no dollar
charge or credit deduction is inferred from the rejected calls.

The diagnostic returned this message (after credential/account-identifier
redaction, if needed):

> anthropic.claude-sonnet-5-5 is not available for this account. You can explore
> other available models on Amazon Bedrock. For additional access options,
> contact AWS Sales at https://aws.amazon.com/contact-us/sales-support/

The separate non-inference availability check reported authorization, entitlement
and regional availability as available/authorized, agreement availability as
`NOT_AVAILABLE`, and an existing use-case form. Those catalog/availability fields
did **not** establish invocation access: the actual runtime request was denied.
We do not infer that another API key, IAM administrator policy, duplicate form or
environment publication would resolve the account/model restriction.

## Evidence and next action

- [Connection settings](../../runs/government-bedrock-connection-20261106T211637.958931Z/settings.json)
- [Exact initial request](../../runs/government-bedrock-connection-20261106T211637.958931Z/request.json)
- [Initial sanitized outcome](../../runs/government-bedrock-connection-20261106T211637.958931Z/summary.json)
- [Read-only availability checks](../../runs/government-bedrock-connection-20261106T211637.958931Z/access_checks.json)
- [Exact diagnostic request](../../runs/government-bedrock-connection-20261106T211637.958931Z/diagnostic.request.json)
- [Sanitized diagnostic result](../../runs/government-bedrock-connection-20261106T211637.958931Z/diagnostic.json)
- [Evidence hashes](../../runs/government-bedrock-connection-20261106T211637.958931Z/sha256.json)
- [Final Bedrock test log](../../runs/government-bedrock-connection-20261106T211637.958931Z/bedrock_tests.txt)
- [OpenAI and walkthrough regression log](../../runs/government-bedrock-connection-20261106T211637.958931Z/openai_regression_tests.txt)

The user can request Sonnet 5.5 access through AWS's stated channel or select a
different available model, for example Sonnet 4.6. Access for that alternative is
not yet tested. A model change must be explicit in settings and reports; both
language conditions must use the same selected model. Tasks 22–30 remain unchanged,
and their previous OpenAI evidence is preserved. AWS credit eligibility has not
been independently verified by this integration.
