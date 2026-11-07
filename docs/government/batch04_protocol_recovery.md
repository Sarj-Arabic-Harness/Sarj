# Tasks 31, 33 and 37: historical expired-token blocker

**Resolved:** the user renewed the credential; the [six fresh trials and adapter repair](batch04_single_call_reruns.md) are recorded separately. The account-access observations below describe the earlier failed attempt.

The six original episodes stopped when Claude proposed multiple tool calls in one response. Our executor requires one sequential call, but the Bedrock request did not constrain parallel generation at the provider. These stops do not establish incorrect government reasoning. The user requested rerunning them on 7 November 2026.

**Current blocker: the configured Bedrock bearer token has expired.** A bounded compatibility request and a plain no-tool request to the previously working `us.anthropic.claude-sonnet-4-6` profile both returned HTTP 403 `AccessDeniedException`. A separate read-only `GetInferenceProfile` check returned the explicit message:

> Bearer Token has expired

No model response, token usage or new benchmark episode was produced. Cost is unknown; no charge or credit deduction is inferred from rejected requests. The network policy and environment-variable binding were ready, which does not establish that the credential is still valid at AWS.

## Prepared recovery

| Task | Arabic tools | English tools |
|---|---|---|
| 31 — Qatar property prerequisites | Not attempted | Not attempted |
| 33 — Kuwait student residence lifecycle | Not attempted | Not attempted |
| 37 — Egypt incorporation dependencies | Not attempted | Not attempted |

Renew or replace the Bedrock API key in AWS and update `SARJ_BEDROCK_API_KEY` through the environment's secure settings. This credential update is needed before inference can resume. No source, task, rubric, limit or runtime code has been changed for this attempted recovery.

The candidate request passes Anthropic's `tool_choice.disable_parallel_tool_use=true` through Converse `additionalModelRequestFields`. The retained Anthropic SDK documents at most one tool use with this option; AWS documents the additional-fields mechanism. **Their combination still requires a successful live compatibility check.** The rejected request does not validate parameter support. We have not enabled an unverified change in the adapter.

After access is restored: verify the provider setting, apply and test the supported adapter change, freeze the six new trials, and retain every outcome. Use the same task resources, evaluation, limits, model and matched tool-language conditions. Keep these targeted reruns separate from the original cohort; do not replace failed records or pool the two setups into a language-performance comparison.

[Original cohort](batch04_live_pilot.md) · [Rerun plan](../../runs/government-bedrock-single-call-recovery-20261107T100946.287661Z/plan.json) · [Compatibility request](../../runs/government-bedrock-single-call-recovery-20261107T100946.287661Z/probe/request.json) · [Plain access diagnostic](../../runs/government-bedrock-single-call-recovery-20261107T100946.287661Z/probe/diagnostic.result.json) · [Explicit expiry evidence](../../runs/government-bedrock-single-call-recovery-20261107T100946.287661Z/probe/profile_access.json) · [Archive checksums](batch04_protocol_recovery_archive.json)
