# Shared public tool interface

Both the paired education/healthcare packs and the isolated team/government
backend project through `runtime/tool_contracts.py` (`sarj-public-tools-v1`).
Canonical tool names, source argument schemas, state, permissions, budgets and
native grading remain authoritative. Public tool definitions retain their
existing descriptions, return schemas, effects and declared errors. Missing
source metadata remains missing; the adapter does not invent an error catalog.

## Requests and provider compatibility

Sarj's internal action remains:

```json
{"type":"tool_call","name":"GET {api_base}/Observation","arguments":{"patient":"SOURCE_PATIENT_ID","code":"GLU"},"call_id":"HOST_CORRELATION_ID"}
```

Native APIs use a reversible API-safe name and one consistent argument wrapper:

```json
{"name":"GET_Observation","arguments":{"arguments":{"patient":"SOURCE_PATIENT_ID","code":"GLU"}}}
```

The outer `arguments` here is the function-call field; the inner `arguments` is
an explicitly declared property of its JSON schema. The entire original source
schema sits under that property. This permits source root `anyOf` constraints
without violating the hosted provider's function-root restrictions. The host
unwraps exactly one declared object and forwards its contents verbatim. Missing
wrappers, extra wrapper fields and non-object arguments fail; the host does not
repair calls or coerce values. The `sarj_final`, `sarj_ask_user` and
`sarj_assistant_message` communication functions retain their own displayed
schemas. Controller versions and argument encoding are in each agent receipt.

The pinned Inspect SDK's nested schema representation previously dropped
`oneOf`, affecting 181 offered tool instances. The native parameter class now
preserves nested schemas as raw JSON. The current audit checks 2,203 offered tool instances across
1,045 inspected versions (530 active Arabic, 500 preserved English reference versions and 15 native workflows) through Inspect's actual OpenAI serializer. The audit
compares the unwrapped source schema exactly and records hashes; it does not
claim that the provider implements every JSON Schema keyword identically.
Host validation stays authoritative.

## Observations and events

Both backends expose public tool messages with `name`, `call_id` and `content`:

```json
{"role":"tool","name":"CANONICAL_NAME","call_id":"HOST_CORRELATION_ID","content":{"ok":true,"result":{"source_field":"actual delivered value"}}}
```

An error has `ok:false` and the actual public `error` object. The declared return
schema describes `result`, not the outer envelope. Native outputs containing
an `error` are wrapped without changing their code, message or commit-state
terms. No commit is inferred from a write effect, a successful request or
private state. Lost acknowledgements retain their original uncertainty. The
complete original native trace remains in `team_record`.

Provider history contains one result linked to its original provider call ID.
The source's duplicate assistant call declaration stays in host-only public-message
metadata; it is not repeated as another native tool call. Actual subsequent
user events are delivered as separate user messages, in order. Native user
questions retain the existing controlled-fact and consent boundaries.

## Verify

```sh
uv run python scripts/audit_tool_interfaces.py --output runs/my-tool-audit.json
uv run python -m unittest discover -s tests -p test_tool_normalization.py -v
uv run python -m unittest discover -s tests -p test_native_tools.py -v
uv run python -m unittest discover -s tests -p test_team_bridge.py -v
uv run python -m unittest discover -s tests -p test_native_integration.py -v
```

These verify software contracts, not task validity, translation meaning or
model quality. The original paired cases and owner review notes remain intact.

LMS source methods retain their names and argument schemas; list/scalar results are reversibly placed in `result.data`. Arabic natural-language projection and the documented oracle-field omission do not change source business state. See [the capability pack](CAPABILITY_WORKFLOWS.md).
