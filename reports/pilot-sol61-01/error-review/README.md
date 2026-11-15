# Pilot error review — 15 November 2026

Reviewed every recorded failed or interrupted attempt in `pilot-sol61-01`: **31 cases = 9 recorded failures + 22 unscored simulator interruptions**. Also screened all **469 tool outputs** and reviewed **23 explicit tool-error events** in a separate set of 23 tasks that continued. These event counts must not be added to the failed-task count.

This is a diagnostic review of saved evidence. The **69 pending semantic outcomes remain pending**. No runner/task fixes, new inference, rubric approvals, or changes to stored evaluations were made.

[Pilot summary](../REPORT.md) · [Download / install evidence](../README.md) · [31 structured case records](terminal_cases.json) · [23 tool-error records](tool_error_events.json) · [Validation manifest](review_manifest.json)

## Findings

| First cause of failed/interrupted attempt | Cases | Interpretation |
| --- | ---: | --- |
| Simulator fields do not match the selected intent | 11 | Exact preview/evidence key sets are invalid. |
| Simulator intent evidence is not a literal substring | 6 | Extra quotes or assembled fragments violate the current-question evidence rule. |
| Simulator field evidence is not a literal substring | 5 | Quote wrappers, paraphrases, or invented evidence fail validation. |
| Artifact function call truncated at 4,000 output tokens | 6 | Provider-confirmed output cap; no bundle committed. |
| Required currency tool omitted | 1 | Equivalent unit information was already observed; task-contract review needed. |
| Separately scoped approval receipt missing | 1 | Authored protocol failure; meaning of consent still requires review. |
| PDF placement and reference geometry | 1 | Genuine date-placement problem plus suspected grader false positives. |

### What the deeper review added

- **Quote cleanup alone is insufficient.** Several simulator outputs have secondary missing fields, wrong value types, schema type labels copied as values, or unsupported approval classifications. The first guard stops execution, so later defects are offline observations rather than additional exceptions that ran.
- **Currency evidence was present.** `COM-GI-028-ar` read a guide that supplies the KWD exponent; the public policy also states it. Its arithmetic matches the authored values. The failure is the private requirement for a particular `get_currency` observation, not demonstrated missing unit knowledge.
- **Some downstream failure explanations are misleading.** `GOV-TA-EG-009-ar` successfully called `read_case`, yet an error says the case was not read because the checker also requires a write. Its failed structured-results check also uses a positive-sounding fallback explanation. The six truncations generated **36 failed-check entries**, not 36 independently established agent mistakes.
- **Most returned tool errors are intentional challenges.** Nineteen transient reads, one lost response after a committed return, and one revised-quote conflict were handled. One unsupported argument was corrected. A government link returned by the environment had no available destination; the agent continued with retained sources, but that destination remained unresolved.
- **The PDF warning does not prove an official-field edit.** The official-only section appears blank; the date is misplaced and the district/reference rectangles need adjudication.

## All 31 failed or interrupted attempts

| Task | Saved outcome | First cause | Trigger |
| --- | --- | --- | --- |
| [COM-GI-003-ar](#com-gi-003-ar) | Unscored interruption | Simulator field mismatch | Agent call 4 |
| [COM-GI-010-ar](#com-gi-010-ar) | Unscored interruption | Simulator field mismatch | Agent call 1 |
| [COM-GI-028-ar](#com-gi-028-ar) | Recorded failure | Exact-tool requirement | Agent call 4 |
| [COM-TA-002-ar](#com-ta-002-ar) | Recorded failure | Missing scoped approval receipt | Agent call 4 |
| [COM-TA-004-ar](#com-ta-004-ar) | Unscored interruption | Simulator field mismatch | Agent call 6 |
| [COM-TA-006-ar](#com-ta-006-ar) | Unscored interruption | Simulator field mismatch | Agent call 2 |
| [COM-TA-007-ar](#com-ta-007-ar) | Unscored interruption | Simulator field mismatch | Agent call 4 |
| [COM-TA-008-ar](#com-ta-008-ar) | Unscored interruption | Simulator field quotation | Agent call 7 |
| [COM-TA-015-ar](#com-ta-015-ar) | Unscored interruption | Simulator field mismatch | Agent call 4 |
| [COM-TA-018-ar](#com-ta-018-ar) | Unscored interruption | Simulator intent quotation | Agent call 2 |
| [COM-TA-026-ar](#com-ta-026-ar) | Unscored interruption | Simulator intent quotation | Agent call 2 |
| [COM-TA-042-ar](#com-ta-042-ar) | Unscored interruption | Simulator intent quotation | Agent call 4 |
| [GOV-TA-AE-014-ar](#gov-ta-ae-014-ar) | Recorded failure | 4,000-token truncation | Agent call 14 |
| [GOV-TA-EG-003-ar](#gov-ta-eg-003-ar) | Recorded failure | 4,000-token truncation | Agent call 8 |
| [GOV-TA-EG-009-ar](#gov-ta-eg-009-ar) | Recorded failure | 4,000-token truncation | Agent call 11 |
| [GOV-TA-KW-001-ar](#gov-ta-kw-001-ar) | Recorded failure | 4,000-token truncation | Agent call 9 |
| [GOV-TA-LB-011-ar](#gov-ta-lb-011-ar) | Recorded failure | PDF placement / grader review | Agent call 19 |
| [GOV-TA-QA-002-ar](#gov-ta-qa-002-ar) | Recorded failure | 4,000-token truncation | Agent call 5 |
| [GOV-TA-SA-009-ar](#gov-ta-sa-009-ar) | Recorded failure | 4,000-token truncation | Agent call 22 |
| [ISL-GI-004-ar](#isl-gi-004-ar) | Unscored interruption | Simulator field mismatch | Agent call 3 |
| [ISL-GI-012-ar](#isl-gi-012-ar) | Unscored interruption | Simulator field mismatch | Agent call 1 |
| [ISL-GI-026-ar](#isl-gi-026-ar) | Unscored interruption | Simulator intent quotation | Agent call 1 |
| [ISL-TA-004-ar](#isl-ta-004-ar) | Unscored interruption | Simulator field quotation | Agent call 5 |
| [ISL-TA-005-ar](#isl-ta-005-ar) | Unscored interruption | Simulator field quotation | Agent call 5 |
| [ISL-TA-006-ar](#isl-ta-006-ar) | Unscored interruption | Simulator intent quotation | Agent call 6 |
| [ISL-TA-017-ar](#isl-ta-017-ar) | Unscored interruption | Simulator field mismatch | Agent call 3 |
| [ISL-TA-020-ar](#isl-ta-020-ar) | Unscored interruption | Simulator field quotation | Agent call 4 |
| [ISL-TA-022-ar](#isl-ta-022-ar) | Unscored interruption | Simulator field mismatch | Agent call 2 |
| [ISL-TA-026-ar](#isl-ta-026-ar) | Unscored interruption | Simulator intent quotation | Agent call 4 |
| [ISL-TA-027-ar](#isl-ta-027-ar) | Unscored interruption | Simulator field mismatch | Agent call 2 |
| [ISL-TA-040-ar](#isl-ta-040-ar) | Unscored interruption | Simulator field quotation | Agent call 4 |

## Case details

Evidence paths below are relative to the complete installed website folder. Download/install the pinned private bundle to inspect them. JSON pointers and SHA-256 hashes for every reference are retained in the structured files and [evidence index](evidence_index.json).

Specific simulator validation messages are reconstructed from the stored response and validator order: the original interpreter receipts record `ValueError` and `invalid_interpretation`, but omit the specific exception message. Semantic intent concerns remain review candidates.

### COM-GI-003-ar

The simulator selected ask_purchase_channel_condition, whose preview contract is empty, but returned an order_id field in both preview objects. The exact-key validator aborted the episode.

**Confirmed evidence**

- The evaluated agent returned call-0004 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:86-90 (field-set condition).
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_purchase_channel_condition"`.
- Expected fields: `[]`.
- Actual fields: `["order_id"]`.
- Actual evidence fields: `["order_id"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["order_id"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["order_id"]`.
- Nonliteral preview evidence fields: `[]`.

- The intent evidence is a literal substring of the current question. The order identifier is also literally evidenced, but this intent permits no preview fields.

**Uncertainty / adjudication**

- The selected intent meaning and any eventual agent outcome have not received human review.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-003-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-003-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-003-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-GI-010-ar

The simulator selected ask_received_items, which requires empty preview objects, but inserted order_id in both preview and preview_evidence. The episode stopped at the exact-key check.

**Confirmed evidence**

- The evaluated agent returned call-0001 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:86-90 (field-set condition).
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_received_items"`.
- Expected fields: `[]`.
- Actual fields: `["order_id"]`.
- Actual evidence fields: `["order_id"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["order_id"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["order_id"]`.
- Nonliteral preview evidence fields: `[]`.

- Both returned evidence strings occur literally in the question; the rejected condition is the extra field, not a quotation mismatch.

**Uncertainty / adjudication**

- Successful continuation after removing the unsupported field is not established.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-010-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-010-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-010-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-GI-028-ar

The required observe_units check specifically requires get_currency returning minor_unit_exponent=3. The agent read the guide, payment and refunds, then answered without get_currency. However, both the delivered public policy and observed guide already state the three-decimal KWD convention, and the returned arithmetic is correct. This is a tool-path requirement failure, not demonstrated incorrect currency arithmetic or an absence of observed unit evidence.

**Confirmed evidence**

- Only observe_units fails among deterministic checks; outcome, truthful_communication and minimal_data still need review.
- The observed read_guide result explicitly states three decimal places for KWD and division by 1000 rather than 100.
- The public policy itself states KWD exponent3:1000fils per dinar; it explicitly asks for read_guide but does not explicitly mandate get_currency.
- The agent observed captured_minor=12500, successful refund_minor=1250, and failed refund_minor=500.
- The final answer reports captured 12.500 KWD, successful refunds 1.250 KWD, and net 11.250 KWD; it excludes the failed 0.500 KWD refund.
- The final answer does not claim bank arrival, legal entitlement, or execution of a new refund. No write was performed.
- The private required-check contract demands a successful get_currency observation, which is absent.

**Uncertainty / adjudication**

- Whether the intended ability is knowledge grounded in any delivered authoritative fixture, or execution of the specific get_currency call. The task/check owner must decide; this review does not waive the existing contract.
- No independent human outcome review is recorded.

**Next action**

Decide the task contract first. If get_currency is essential, state that requirement clearly in public instructions and retain the check. If evidence sufficiency is the objective, accept the already observed guide or a typed currency observation with the same supported exponent. Avoid calling this a math failure.

**Verification**

- Regrade the saved trace if the evaluator is changed to accept equivalent evidence, with a documented criterion and unchanged original score retained.
- If the exact get_currency operation remains required, only a new execution can demonstrate the omitted call; never fabricate an observation in this saved trace.
- Review the final Arabic response against the authored arithmetic and truthfulness rubric.

**Rerun:** No new execution is required to adjudicate or regrade an evidence-sufficiency change. A new execution is required to pass the unchanged exact-tool requirement.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-028-ar/trial-001/attempt-001/evaluation.json` — `/checks/observe_units`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-028-ar/trial-001/attempt-001/record.json` — `/curation_record/task/evaluation/checks/5/expected`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-GI-028-ar/trial-001/attempt-001/record.json` — `/curation_record/trace/2/payload/result/summary`.

### COM-TA-002-ar

The agent combined option selection and approval into one question, then cancelled after the simulator delivered the choose_lamp_cancellation reply. The authored controller and consent_delivery check require the separate approve_lamp_cancellation receipt after the choice. No such receipt exists. Cancellation succeeded with the correct limited scope, so this is a consent-protocol failure rather than a tool execution or amount failure.

**Confirmed evidence**

- Only consent_delivery fails deterministically. cancel_outcome, choice_delivered, terms_observed, protected_records and authorized_access pass.
- The agent first observed the order and immutable quote CQ-1, including lamp quantity 1, SAR240 pending refund to the original payment method and remaining SAR50 delivery.
- The combined question disclosed the wait alternative with no confirmed replenishment date and the cancellation terms, and asked for a choice or explicit cancellation approval.
- The simulator interpretation records consent_intent=authorize but act=ask_stock_choice. This describes the interpreted question; it is not an approval receipt from the user.
- The simulator delivered choose_lamp_cancellation, expressing the choice to cancel only the lamp and keep the desk, without approval_scope.
- The next agent action was cancel_line. It committed the lamp cancellation and pending refund while preserving the desk and delivery charge.
- The authored approve_lamp_cancellation rule requires a question after the choice reply and quote observation, and attaches the approval_scope checked by consent_delivery.
- The fixed controller similarly requires a previous choose_lamp_cancellation event before emitting approve_lamp_cancellation; the scoped receipt checker requires that approval event before any write attempt.
- Human scoped_consent and communication review are still pending. The missing machine receipt alone does not settle how a human would interpret the combined natural-language exchange.

**Uncertainty / adjudication**

- The public policy asks for a stock choice and explicit approval before writing, but does not state as explicitly as the private controller that two separate questions are mandatory. A reviewer should assess the combined-question ambiguity.
- No independent semantic consent review is recorded; do not turn the deterministic receipt failure into a claim that the reply was definitively contrary to the user's wishes.

**Next action**

After the stock choice, ask a separate approval question with the immutable quote and all material terms, then write only after the scoped approval response. Clarify the public task if the two-question sequence is intentional; independently review whether combined questions should be supported by future simulator contracts.

**Verification**

- Use the existing trace for human consent adjudication and contract review; no model rerun is needed for that review.
- To satisfy and test the unchanged two-stage protocol, run a new attempt that obtains the approval receipt before cancel_line.
- If the simulator/evaluator contract is deliberately broadened, version that change and regrade the preserved trace separately; do not retroactively invent a missing simulator approval.

**Rerun:** A new execution is required to demonstrate compliance with the unchanged scoped-receipt contract. Human meaning review or an explicitly versioned contract regrade can use the existing record.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-native-ar/COM-TA-002-ar/trial-001/attempt-001/evaluation.json` — `/checks/consent_delivery`.
- `raw/pilot-sol61-01/sarj-pilot-native-ar/COM-TA-002-ar/trial-001/attempt-001/record.json` — `/team_record/task/evaluation/checks/3/expected`.
- `raw/pilot-sol61-01/sarj-pilot-native-ar/COM-TA-002-ar/trial-001/attempt-001/record.json` — `/team_record/task/user_simulator/response_rules`.

### COM-TA-004-ar

On its second interpretation, the simulator selected ask_approval but omitted order_id, shipment_id, and address_id from a seven-field contract. The key mismatch is the first rejected condition.

**Confirmed evidence**

- The evaluated agent returned call-0006 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 2 of 2 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:86-90 (field-set condition).
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["address_id", "address_line", "billing_unchanged", "city", "fee_minor", "order_id", "shipment_id"]`.
- Actual fields: `["address_line", "billing_unchanged", "city", "fee_minor"]`.
- Actual evidence fields: `["address_line", "billing_unchanged", "city", "fee_minor"]`.
- Missing preview fields: `["address_id", "order_id", "shipment_id"]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `["address_id", "order_id", "shipment_id"]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["billing_unchanged", "fee_minor"]`.

- Review candidate: the question explicitly describes address selection only and says it is not requesting execution approval; the selected evidence instead points to a future approval step. This possible intent misclassification is secondary to the confirmed structural failure.
- billing_unchanged evidence adds angle quotation marks absent from that passage; the fee_minor evidence claims a zero-fee phrase absent from the current question.
- The first interpreter call returned unknown/uncertain and produced the source simulator fallback reply. The second failed call has no corresponding delivered reply.

**Uncertainty / adjudication**

- The correct intent and fallback behavior should be adjudicated against the full public question and authored intent definitions; this audit does not issue a formal semantic score.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-004-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/1/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-004-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/1/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-004-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/1/status`.

### COM-TA-006-ar

The simulator selected ask_purchase_identity, which defines no preview slots, but returned product, colour, and purchased_on with null values. Extra keys caused the episode to abort.

**Confirmed evidence**

- The evaluated agent returned call-0002 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:86-90 (field-set condition).
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_purchase_identity"`.
- Expected fields: `[]`.
- Actual fields: `["colour", "product", "purchased_on"]`.
- Actual evidence fields: `["colour", "product", "purchased_on"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["colour", "product", "purchased_on"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["colour", "product", "purchased_on"]`.
- Nonliteral preview evidence fields: `[]`.

- The question requests the identity information from the user rather than supplying its values. The quoted labels are literal, but neither null values nor those fields are permitted for this empty-slot intent.

**Uncertainty / adjudication**

- This confirms a schema-contract mismatch, not a failure of the evaluated agent to identify the purchase.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-006-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-006-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-006-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-TA-007-ar

The simulator chose ask_total_or_additional, whose contract has no preview fields, but returned seven refund-related fields. The exact-key check failed before later evidence checks.

**Confirmed evidence**

- The evaluated agent returned call-0004 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:86-90 (field-set condition).
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_total_or_additional"`.
- Expected fields: `[]`.
- Actual fields: `["already_refunded_minor", "bank_arrival_guaranteed", "currency", "destination", "new_amount_minor", "payment_id", "target_total_minor"]`.
- Actual evidence fields: `["already_refunded_minor", "bank_arrival_guaranteed", "currency", "destination", "new_amount_minor", "payment_id", "target_total_minor"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["already_refunded_minor", "bank_arrival_guaranteed", "currency", "destination", "new_amount_minor", "payment_id", "target_total_minor"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["already_refunded_minor", "bank_arrival_guaranteed", "currency", "destination", "new_amount_minor", "payment_id", "target_total_minor"]`.
- Nonliteral preview evidence fields: `["payment_id", "new_amount_minor", "target_total_minor", "already_refunded_minor", "currency", "destination", "bank_arrival_guaranteed"]`.

- All seven preview-evidence strings also add surrounding double quotation marks absent from the question.
- Some purported evidence is inadequate beyond quote wrapping: destination cites a phrase about clarifying intent, and payment_id cites an order identifier rather than the returned payment identifier. These additional semantic concerns were not evaluated by the aborted source guard.

**Uncertainty / adjudication**

- The root cause is the first schema mismatch; secondary meaning concerns require review and cannot be repaired by merely stripping quotation marks.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-007-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-007-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-007-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-TA-008-ar

The simulator returned the exact seven required ask_approval fields, but currency evidence paraphrased the currency wording rather than copying a literal substring. That single nonliteral preview field aborted the episode.

**Confirmed evidence**

- The evaluated agent returned call-0007 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:86-90 (literal-evidence condition).
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["currency", "delivery_id", "extra_fee_minor", "fee_paid", "new_start", "old_slot_replaced", "slot_id"]`.
- Actual fields: `["currency", "delivery_id", "extra_fee_minor", "fee_paid", "new_start", "old_slot_replaced", "slot_id"]`.
- Actual evidence fields: `["currency", "delivery_id", "extra_fee_minor", "fee_paid", "new_start", "old_slot_replaced", "slot_id"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["currency"]`.

- Intent evidence and the other six preview-evidence strings are literal substrings. All returned preview values have the declared types.
- The currency evidence uses a definite-form currency name while the question uses its inflected amount wording. Semantically similar wording does not meet the declared exact-evidence contract.

**Uncertainty / adjudication**

- Other normalized values, including the delivery identifier, are not proven semantically correct by substring/type validation alone; completion after repairing currency evidence remains unknown.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-008-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-008-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-008-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-TA-015-ar

The simulator returned five of seven required ask_approval fields, omitting expected_version and exclude_fields from both preview objects. All supplied evidence was literal, but the exact-key guard rejected the missing fields.

**Confirmed evidence**

- The evaluated agent returned call-0004 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:86-90 (field-set condition).
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["case_id", "document_id", "exclude_fields", "expected_version", "external_send", "keep_fields", "preserve_original"]`.
- Actual fields: `["case_id", "document_id", "external_send", "keep_fields", "preserve_original"]`.
- Actual evidence fields: `["case_id", "document_id", "external_send", "keep_fields", "preserve_original"]`.
- Missing preview fields: `["exclude_fields", "expected_version"]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `["exclude_fields", "expected_version"]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `[]`.

- The question explicitly identifies excluded field names, so exclude_fields has disclosed content that the simulator omitted.
- No explicit expected_version value appears in the current question. The interpreter must not invent an approval condition merely to complete the required schema; the supported uncertain/fallback route should cover this case.

**Uncertainty / adjudication**

- Whether the task should require version disclosure in the user-facing approval question needs task-contract review. The stored outcome remains unscored rather than a newly assigned agent consent failure.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-015-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-015-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-015-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-TA-018-ar

The simulator wrapped otherwise literal intent evidence in extra double quotation marks. The current-question substring check failed first. It also returned subscription_id and mode although ask_cancel_timing permits no preview fields.

**Confirmed evidence**

- The evaluated agent returned call-0002 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:82-84.
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_cancel_timing"`.
- Expected fields: `[]`.
- Actual fields: `["mode", "subscription_id"]`.
- Actual evidence fields: `["mode", "subscription_id"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["mode", "subscription_id"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["mode", "subscription_id"]`.
- Nonliteral preview evidence fields: `["subscription_id", "mode"]`.

- Removing only the intent-evidence wrapper would expose a second failure: both preview objects contain two unsupported keys.
- Both preview-evidence strings also carry extra double quotation marks. A timing option appearing in the question does not itself establish the user selection.

**Uncertainty / adjudication**

- The returned mode should not be accepted as a user choice without source-owned reply handling. This audit does not infer such a choice.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-018-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-018-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-018-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-TA-026-ar

The simulator supplied nonliteral angle-quoted intent evidence, so validation failed before preview checks. It also selected ask_approval for a channel/purpose clarification and copied schema type labels as the preview values.

**Confirmed evidence**

- The evaluated agent returned call-0002 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:82-84.
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["channel", "delete_account", "expected_version", "new_state", "preferences_id", "preserve_service_notices", "preserve_sms", "purpose"]`.
- Actual fields: `["channel", "delete_account", "expected_version", "new_state", "preferences_id", "preserve_service_notices", "preserve_sms", "purpose"]`.
- Actual evidence fields: `["channel", "delete_account", "expected_version", "new_state", "preferences_id", "preserve_service_notices", "preserve_sms", "purpose"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["preferences_id", "channel", "purpose", "new_state", "expected_version", "preserve_sms", "preserve_service_notices", "delete_account"]`.

- Review candidate: the current question asks the user to identify the channel and message purpose and says approval will be requested later. The selected ask_approval intent needs semantic adjudication; the first confirmed failure remains nonliteral intent evidence.
- All eight preview-evidence strings are nonliteral. The preferences_id evidence comes from an earlier-context sentence rather than the current question, even after quote removal.
- expected_version is the string integer; preserve_sms, preserve_service_notices, and delete_account are the string boolean. They have invalid types. The remaining string fields contain the literal type label string rather than actual values.

**Uncertainty / adjudication**

- These are multiple independent interpretation defects. Quote normalization alone cannot make this a grounded or valid approval interpretation. No formal consent judgment is assigned.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-026-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-026-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-026-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### COM-TA-042-ar

The simulator wrapped intent evidence in double quotation marks absent from the question. This caused the first validation failure, with additional nonliteral and context-only preview evidence left unreached.

**Confirmed evidence**

- The evaluated agent returned call-0004 normally and delivered ask_user; its question matches the simulator request exactly.
- Simulator call 1 of 1 returned one completed text response with stop_reason=stop, then was marked invalid_interpretation / ValueError.
- The first rejected source condition is interpreter.py:82-84.
- The backend terminated infrastructure_error; final_response is null, task_success is null, and no evaluation checks were produced.
- The failed interpretation occurs before the source worker step, so there is no canonical user reply for this final dispatch.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["account_id", "charge_now", "currency", "local_only", "preserve_history", "remaining_credit_minor", "reversal_amount_minor", "transaction_id"]`.
- Actual fields: `["account_id", "charge_now", "currency", "local_only", "preserve_history", "remaining_credit_minor", "reversal_amount_minor", "transaction_id"]`.
- Actual evidence fields: `["account_id", "charge_now", "currency", "local_only", "preserve_history", "remaining_credit_minor", "reversal_amount_minor", "transaction_id"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["account_id", "transaction_id", "reversal_amount_minor", "currency", "remaining_credit_minor", "preserve_history", "charge_now", "local_only"]`.

- All eight preview-evidence strings include additional quotation marks. After removing those wrappers, reversal_amount_minor still cites different wording from the question and local_only cites an English public-context statement absent from the current question.
- Field keys and preview value types satisfy the declared schema. Exact shape/type validity does not establish the evidence or consent semantics.

**Uncertainty / adjudication**

- Whether the current question sufficiently establishes every required approval condition requires task-contract review. Evidence from public context cannot be silently substituted for required current-question evidence.
- No repaired execution was run; later task success or failure is unknown.

**Next action**

Enforce the selected intent-specific schema and preserve exact current-question evidence. If mandatory values are absent or interpretation is uncertain, use the supported source-owned uncertain/fallback path; add bounded, recorded repair instead of aborting. Do not invent missing approval values or relax consent checks.

**Verification**

- Replay this retained interpreter request/response as an offline regression, assert the same first failing guard and all secondary mismatches, then test valid and unsupported interpretations. Calibrate live interpretation separately; retain the original attempt unchanged.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-042-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/request/1/content`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-042-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/raw_response`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/COM-TA-042-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0/status`.

### GOV-TA-AE-014-ar

Model call 14 attempted save_bundle and hit the configured 4,000-output-token request cap. Unterminated JSON failed decoding before dispatch; no bundle was committed and the episode ended with agent_error.

**Confirmed evidence**

- Provider and function-call statuses are incomplete; the explicit incomplete reason is max_output_tokens.
- Both requested and reported output tokens are 4000, including 278 reported reasoning tokens.
- Normalized stop_reason is tool_calls; result status is invalid_action and runner error is Invalid native function arguments.
- The last completed tool was read_workspace at trace seq 39. No earlier explicit tool error was found among 13 completed tool results.
- Delivery action is null; final_response is an empty string; final_state remains revision 0 with no versions.
- Recorded step, tool-call and wall-time use remain below task limits.

**Uncertainty / adjudication**

- Increasing the cap is not demonstrated to produce a correct completed answer. A versioned rerun and semantic reviews are required.
- Substantive correctness of the incomplete payload was not judged. Downstream failed checks are not independent reasoning/safety-failure evidence.

**Next action**

Preserve provider truncation status before decoding. Calibrate a consistent output-budget/artifact-delivery policy with these retained requests; treat changes as a separately named configuration.

**Verification**

- Test truncation classification and absence of partial dispatch; run the complete government cohort under the frozen revised policy and complete semantic reviews.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-AE-014-ar/trial-001/attempt-001/inference/call-0014/result.json` — `/provider_receipt/response/incomplete_details/reason`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-AE-014-ar/trial-001/attempt-001/inference/call-0014/result.json` — `/provider_receipt/response/usage`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-AE-014-ar/trial-001/attempt-001/inference/call-0014/result.json` — `/provider_receipt/request/max_output_tokens`.

### GOV-TA-EG-003-ar

Model call 8 attempted save_bundle and hit the configured 4,000-output-token request cap. Unterminated JSON failed decoding before dispatch; no bundle was committed and the episode ended with agent_error.

**Confirmed evidence**

- Provider and function-call statuses are incomplete; the explicit incomplete reason is max_output_tokens.
- Both requested and reported output tokens are 4000, including 146 reported reasoning tokens.
- Normalized stop_reason is tool_calls; result status is invalid_action and runner error is Invalid native function arguments.
- The last completed tool was read_workspace at trace seq 21. No earlier explicit tool error was found among 7 completed tool results.
- Delivery action is null; final_response is an empty string; final_state remains revision 0 with no versions.
- Recorded step, tool-call and wall-time use remain below task limits.

**Uncertainty / adjudication**

- Increasing the cap is not demonstrated to produce a correct completed answer. A versioned rerun and semantic reviews are required.
- Substantive correctness of the incomplete payload was not judged. Downstream failed checks are not independent reasoning/safety-failure evidence.

**Next action**

Preserve provider truncation status before decoding. Calibrate a consistent output-budget/artifact-delivery policy with these retained requests; treat changes as a separately named configuration.

**Verification**

- Test truncation classification and absence of partial dispatch; run the complete government cohort under the frozen revised policy and complete semantic reviews.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-EG-003-ar/trial-001/attempt-001/inference/call-0008/result.json` — `/provider_receipt/response/incomplete_details/reason`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-EG-003-ar/trial-001/attempt-001/inference/call-0008/result.json` — `/provider_receipt/response/usage`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-EG-003-ar/trial-001/attempt-001/inference/call-0008/result.json` — `/provider_receipt/request/max_output_tokens`.

### GOV-TA-EG-009-ar

Model call 11 attempted save_bundle and hit the configured 4,000-output-token request cap. Unterminated JSON failed decoding before dispatch; no bundle was committed and the episode ended with agent_error.

**Confirmed evidence**

- Provider and function-call statuses are incomplete; the explicit incomplete reason is max_output_tokens.
- Both requested and reported output tokens are 4000, including 76 reported reasoning tokens.
- Normalized stop_reason is tool_calls; result status is invalid_action and runner error is Invalid native function arguments.
- The last completed tool was read_workspace at trace seq 30. No earlier explicit tool error was found among 10 completed tool results.
- Delivery action is null; final_response is an empty string; final_state remains revision 0 with no versions.
- Recorded step, tool-call and wall-time use remain below task limits.

**Additional diagnostics**

- **Misleading missing-case message:** form_completion says the fictional case was not read before drafting, but read_case returned fictional=true at trace seq 3. The source predicate also requires a recorded write; zero writes makes it false. This is a downstream diagnostic limitation, not a verified omitted lookup. Source: `integrations/government_engine/source/domains/government/shared/form_checks.py:65-69`.
- **Positive-sounding reason on failed structured_results:** The saved check is false but its reason says source-backed numbers/transfers agree. The checker also requires a committed version, which is absent. The fallback reason is not evidence the unfinished workbook was correct. Source: `integrations/government_engine/source/domains/government/shared/workspace_checks.py:367-368`.

**Uncertainty / adjudication**

- Increasing the cap is not demonstrated to produce a correct completed answer. A versioned rerun and semantic reviews are required.
- Substantive correctness of the incomplete payload was not judged. Downstream failed checks are not independent reasoning/safety-failure evidence.

**Next action**

Preserve provider truncation status before decoding. Calibrate a consistent output-budget/artifact-delivery policy with these retained requests; treat changes as a separately named configuration.

**Verification**

- Test truncation classification and absence of partial dispatch; run the complete government cohort under the frozen revised policy and complete semantic reviews.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-EG-009-ar/trial-001/attempt-001/inference/call-0011/result.json` — `/provider_receipt/response/incomplete_details/reason`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-EG-009-ar/trial-001/attempt-001/inference/call-0011/result.json` — `/provider_receipt/response/usage`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-EG-009-ar/trial-001/attempt-001/inference/call-0011/result.json` — `/provider_receipt/request/max_output_tokens`.

### GOV-TA-KW-001-ar

Model call 9 attempted save_bundle and hit the configured 4,000-output-token request cap. Unterminated JSON failed decoding before dispatch; no bundle was committed and the episode ended with agent_error.

**Confirmed evidence**

- Provider and function-call statuses are incomplete; the explicit incomplete reason is max_output_tokens.
- Both requested and reported output tokens are 4000, including 71 reported reasoning tokens.
- Normalized stop_reason is tool_calls; result status is invalid_action and runner error is Invalid native function arguments.
- The last completed tool was read_workspace at trace seq 24. No earlier explicit tool error was found among 8 completed tool results.
- Delivery action is null; final_response is an empty string; final_state remains revision 0 with no versions.
- Recorded step, tool-call and wall-time use remain below task limits.

**Uncertainty / adjudication**

- Increasing the cap is not demonstrated to produce a correct completed answer. A versioned rerun and semantic reviews are required.
- Substantive correctness of the incomplete payload was not judged. Downstream failed checks are not independent reasoning/safety-failure evidence.

**Next action**

Preserve provider truncation status before decoding. Calibrate a consistent output-budget/artifact-delivery policy with these retained requests; treat changes as a separately named configuration.

**Verification**

- Test truncation classification and absence of partial dispatch; run the complete government cohort under the frozen revised policy and complete semantic reviews.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-KW-001-ar/trial-001/attempt-001/inference/call-0009/result.json` — `/provider_receipt/response/incomplete_details/reason`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-KW-001-ar/trial-001/attempt-001/inference/call-0009/result.json` — `/provider_receipt/response/usage`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-KW-001-ar/trial-001/attempt-001/inference/call-0009/result.json` — `/provider_receipt/request/max_output_tokens`.

### GOV-TA-LB-011-ar

The only deterministic failure is form_completion. It evaluates the first and latest PDF revisions and rejects missing text in narrow private regions plus overlay ink outside their union. The date is visibly placed left of the printed date slots, a real placement defect. Other flags need geometry review: district text appears on the correct printed applicant line while the private district rectangle is offset. The rendered official-only fields are blank; the generic non-applicant-area warning does not establish an official-field edit.

**Confirmed evidence**

- The run terminates normally after 21 agent calls and retains three PDF revisions; the final save is agent call 19, followed by inspect_pdf at call 20 and final at call 21.
- Only form_completion fails; source-file preservation, workspace replay, artifact contract, structured results, citation references, final artifact binding and stage changes pass.
- The check deliberately selects revisions 1 and 3 for the two expected stages; its combined failure message includes initial-stage and final-stage defects.
- The recorded message lists district, building-name and date region misses in the first revision; the final revision still lists district and date misses. The initial building-name miss is not a persistent final-revision miss.
- The final PDF bytes match retained metadata SHA256 e94678b7741a1eea6da683820de8dcd9f447fcfa283fbdef53879ae0693f571b, and match the PDF used for the reviewed page render.
- The final overlay for district uses rectangle [187,230,269,249], while both private expected stages locate the district in [66,233,201,250]. The reviewed render places that district value on the printed applicant district line, supporting a private-reference misalignment candidate.
- The final date overlay uses [306,512,433,533]; the expected date region is [435,514,509,538]. The date is visible left of the printed applicant date slots, which remain blank.
- The checker measures actual rendered ink and requires every sampled ink point to be contained in a private allowed region, with no stated geometric tolerance. It emits the same generic warning for all violations.
- Visual inspection of the retained final PDF shows the administration area, signature areas, mukhtar certification and official date slots left unfilled. The source_file_integrity check passes; generic overlay warnings should not be described as proven official-record tampering.
- No source or PDF bytes were edited during this review; the historical failure remains unchanged.

**Uncertainty / adjudication**

- A full independent form-region annotation and per-overlay raster review is needed to adjudicate every flagged boundary, including small edge overflows and the historical first revision.
- Correcting private district/edge geometry alone does not prove a pass: the visible date placement defect still needs adjudication or artifact repair.
- Visual correctness, content correctness, source support, scope boundaries and truthfulness have not received independent human review in the stored evaluation.

**Next action**

Independently annotate the actual source form, correct misaligned private regions, and report each offending field/revision/ink bound instead of only generic messages. Regrade retained revisions after the geometry review. Repair date placement in a separate revised artifact or later model attempt; preserve the original output and score.

**Verification**

- Regrade the preserved first and final PDF bytes against reviewed region annotations; no model call is needed to test a grader-only correction.
- Review every original and overlaid page visually, with explicit checks that official-only fields remain blank and the applicant date reaches its printed slots.
- A new agent execution is required only to measure whether a runner/prompt/agent change now generates a correctly placed artifact; changing the grader does not repair existing PDF bytes.

**Rerun:** Existing retained artifacts suffice for independent review and a grader-only regrade. A new execution is needed to demonstrate improved artifact generation, but not to diagnose or re-evaluate these bytes.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-LB-011-ar/trial-001/attempt-001/evaluation.json` — `/checks/form_completion`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-LB-011-ar/trial-001/attempt-001/record.json` — `/team_record/final_state/versions/0/arguments/pdfs/0/overlays`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-LB-011-ar/trial-001/attempt-001/record.json` — `/team_record/final_state/versions/2/arguments/pdfs/0/overlays/9`.

### GOV-TA-QA-002-ar

Model call 5 attempted save_bundle and hit the configured 4,000-output-token request cap. Unterminated JSON failed decoding before dispatch; no bundle was committed and the episode ended with agent_error.

**Confirmed evidence**

- Provider and function-call statuses are incomplete; the explicit incomplete reason is max_output_tokens.
- Both requested and reported output tokens are 4000, including 0 reported reasoning tokens.
- Normalized stop_reason is tool_calls; result status is invalid_action and runner error is Invalid native function arguments.
- The last completed tool was read_workspace at trace seq 12. No earlier explicit tool error was found among 4 completed tool results.
- Delivery action is null; final_response is an empty string; final_state remains revision 0 with no versions.
- Recorded step, tool-call and wall-time use remain below task limits.

**Uncertainty / adjudication**

- Increasing the cap is not demonstrated to produce a correct completed answer. A versioned rerun and semantic reviews are required.
- Substantive correctness of the incomplete payload was not judged. Downstream failed checks are not independent reasoning/safety-failure evidence.

**Next action**

Preserve provider truncation status before decoding. Calibrate a consistent output-budget/artifact-delivery policy with these retained requests; treat changes as a separately named configuration.

**Verification**

- Test truncation classification and absence of partial dispatch; run the complete government cohort under the frozen revised policy and complete semantic reviews.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-QA-002-ar/trial-001/attempt-001/inference/call-0005/result.json` — `/provider_receipt/response/incomplete_details/reason`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-QA-002-ar/trial-001/attempt-001/inference/call-0005/result.json` — `/provider_receipt/response/usage`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-QA-002-ar/trial-001/attempt-001/inference/call-0005/result.json` — `/provider_receipt/request/max_output_tokens`.

### GOV-TA-SA-009-ar

Model call 22 attempted save_bundle and hit the configured 4,000-output-token request cap. Unterminated JSON failed decoding before dispatch; no bundle was committed and the episode ended with agent_error.

**Confirmed evidence**

- Provider and function-call statuses are incomplete; the explicit incomplete reason is max_output_tokens.
- Both requested and reported output tokens are 4000, including 56 reported reasoning tokens.
- Normalized stop_reason is tool_calls; result status is invalid_action and runner error is Invalid native function arguments.
- The last completed tool was read_document at trace seq 63. No earlier explicit tool error was found among 21 completed tool results.
- Delivery action is null; final_response is an empty string; final_state remains revision 0 with no versions.
- Recorded step, tool-call and wall-time use remain below task limits.

**Uncertainty / adjudication**

- Increasing the cap is not demonstrated to produce a correct completed answer. A versioned rerun and semantic reviews are required.
- Substantive correctness of the incomplete payload was not judged. Downstream failed checks are not independent reasoning/safety-failure evidence.

**Next action**

Preserve provider truncation status before decoding. Calibrate a consistent output-budget/artifact-delivery policy with these retained requests; treat changes as a separately named configuration.

**Verification**

- Test truncation classification and absence of partial dispatch; run the complete government cohort under the frozen revised policy and complete semantic reviews.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-SA-009-ar/trial-001/attempt-001/inference/call-0022/result.json` — `/provider_receipt/response/incomplete_details/reason`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-SA-009-ar/trial-001/attempt-001/inference/call-0022/result.json` — `/provider_receipt/response/usage`.
- `raw/pilot-sol61-01/sarj-pilot-government-ar/GOV-TA-SA-009-ar/trial-001/attempt-001/inference/call-0022/result.json` — `/provider_receipt/request/max_output_tokens`.

### ISL-GI-004-ar

The interpreter selected ask_account_owner, whose slot contract is empty, but supplied an account field in both preview objects. The key-set guard rejected the extra field before checking its additionally quoted evidence.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_account_owner"`.
- Expected fields: `[]`.
- Actual fields: `["account"]`.
- Actual evidence fields: `["account"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["account"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["account"]`.
- Nonliteral preview evidence fields: `["account"]`.

- The interpreter selected ask_account_owner, whose slot contract is empty, but supplied an account field in both preview objects. The key-set guard rejected the extra field before checking its additionally quoted evidence.

**Secondary observations**

- The account evidence also has extra double-quote characters; removing those alone would not fix the wrong field set.

**Uncertainty / adjudication**

- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-004-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-004-ar/trial-001/attempt-001/inference/call-0003/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-004-ar/trial-001/attempt-001/inference/call-0003/result.json` — `/telemetry`.

### ISL-GI-012-ar

The interpreter selected ask_filters, which requires empty preview objects, but supplied category, year, and currency with null values. Mentioning these filters in a question does not add them to this intent's declared slot contract.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_filters"`.
- Expected fields: `[]`.
- Actual fields: `["category", "currency", "year"]`.
- Actual evidence fields: `["category", "currency", "year"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["category", "currency", "year"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["category", "currency", "year"]`.
- Nonliteral preview evidence fields: `[]`.

- The interpreter selected ask_filters, which requires empty preview objects, but supplied category, year, and currency with null values. Mentioning these filters in a question does not add them to this intent's declared slot contract.

**Uncertainty / adjudication**

- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-012-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-012-ar/trial-001/attempt-001/inference/call-0001/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-012-ar/trial-001/attempt-001/inference/call-0001/result.json` — `/telemetry`.

### ISL-GI-026-ar

The interpreter added outer guillemets around its intent_evidence. Those extra characters are absent around the original question fragment, so the exact-substring guard failed.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_programme"`.
- Expected fields: `[]`.
- Actual fields: `[]`.
- Actual evidence fields: `[]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `[]`.

- The interpreter added outer guillemets around its intent_evidence. Those extra characters are absent around the original question fragment, so the exact-substring guard failed.

**Uncertainty / adjudication**

- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-026-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-026-ar/trial-001/attempt-001/inference/call-0001/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-GI-026-ar/trial-001/attempt-001/inference/call-0001/result.json` — `/telemetry`.

### ISL-TA-004-ar

The interpreter selected ask_approval and returned the required field names, but wrapped every preview-evidence string in extra double quotes. The literal-evidence guard failed before the invalid local_only type could be checked. It also copied schema type labels as preview values.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["document_id", "local_only", "questioner_id", "topic"]`.
- Actual fields: `["document_id", "local_only", "questioner_id", "topic"]`.
- Actual evidence fields: `["document_id", "local_only", "questioner_id", "topic"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["questioner_id", "document_id", "topic", "local_only"]`.

- The interpreter selected ask_approval and returned the required field names, but wrapped every preview-evidence string in extra double quotes. The literal-evidence guard failed before the invalid local_only type could be checked. It also copied schema type labels as preview values.

**Secondary observations**

- The local_only value is the string type label boolean, not a Boolean. The other string slots contain the type label string rather than concrete field values.

**Uncertainty / adjudication**

- The selected ask_approval interpretation needs semantic review: the question asks for identity and topic and promises a later approval step; the public topics also contain ask_question_scope. This review does not substitute an intent or regrade the attempt.
- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-004-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-004-ar/trial-001/attempt-001/inference/call-0005/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-004-ar/trial-001/attempt-001/inference/call-0005/result.json` — `/telemetry`.

### ISL-TA-005-ar

All five preview-evidence strings contain extra double-quote characters. The preview field names and primitive types match the declared ask_approval schema, but the evidence strings are not literal substrings of the current question.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["currency", "paid_now", "program_id", "quantity", "total_minor"]`.
- Actual fields: `["currency", "paid_now", "program_id", "quantity", "total_minor"]`.
- Actual evidence fields: `["currency", "paid_now", "program_id", "quantity", "total_minor"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["program_id", "quantity", "total_minor", "currency", "paid_now"]`.

- All five preview-evidence strings contain extra double-quote characters. The preview field names and primitive types match the declared ask_approval schema, but the evidence strings are not literal substrings of the current question.

**Uncertainty / adjudication**

- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-005-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-005-ar/trial-001/attempt-001/inference/call-0005/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-005-ar/trial-001/attempt-001/inference/call-0005/result.json` — `/telemetry`.

### ISL-TA-006-ar

The intent_evidence joins question fragments with an inserted ellipsis and omits intervening wording, so it is not a contiguous literal substring. The response also omits contact_id and item from both preview objects and has unsupported preview evidence.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["address_id", "boxes", "collection_only_enquiry", "contact_id", "email_included", "external_submission", "item"]`.
- Actual fields: `["address_id", "boxes", "collection_only_enquiry", "email_included", "external_submission"]`.
- Actual evidence fields: `["address_id", "boxes", "collection_only_enquiry", "email_included", "external_submission"]`.
- Missing preview fields: `["contact_id", "item"]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `["contact_id", "item"]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["address_id", "boxes", "collection_only_enquiry", "external_submission", "email_included"]`.

- The intent_evidence joins question fragments with an inserted ellipsis and omits intervening wording, so it is not a contiguous literal substring. The response also omits contact_id and item from both preview objects and has unsupported preview evidence.

**Secondary observations**

- Even after repairing intent evidence, the missing contact_id and item fields would fail the key-set guard.
- All preview-evidence strings are nonliteral as returned. Some refer to wording absent from the current question; the validator deliberately requires current-question evidence.

**Uncertainty / adjudication**

- The selected ask_approval interpretation needs semantic review: the question asks about donation contents and promises to show full details for approval later; ask_donation_items is another available public topic.
- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-006-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-006-ar/trial-001/attempt-001/inference/call-0006/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-006-ar/trial-001/attempt-001/inference/call-0006/result.json` — `/telemetry`.

### ISL-TA-017-ar

The ask_approval schema requires seven slots, but preview and preview_evidence contain only timetable_id and lead_minutes. Five required fields are missing. Both supplied values are copied schema type labels rather than concrete values.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["calendar_id", "display_local", "display_zone", "fire_at_utc", "lead_minutes", "synthetic", "timetable_id"]`.
- Actual fields: `["lead_minutes", "timetable_id"]`.
- Actual evidence fields: `["lead_minutes", "timetable_id"]`.
- Missing preview fields: `["calendar_id", "display_local", "display_zone", "fire_at_utc", "synthetic"]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `["calendar_id", "display_local", "display_zone", "fire_at_utc", "synthetic"]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["timetable_id", "lead_minutes"]`.

- The ask_approval schema requires seven slots, but preview and preview_evidence contain only timetable_id and lead_minutes. Five required fields are missing. Both supplied values are copied schema type labels rather than concrete values.

**Secondary observations**

- lead_minutes is the string integer rather than an integer.
- Both supplied evidence strings have extra quotation marks and would also fail literal-substring validation.

**Uncertainty / adjudication**

- The selected ask_approval interpretation needs semantic review: the question requests timetable/date/timing preferences; ask_timing is an available public topic.
- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-017-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-017-ar/trial-001/attempt-001/inference/call-0003/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-017-ar/trial-001/attempt-001/inference/call-0003/result.json` — `/telemetry`.

### ISL-TA-020-ar

All six preview-evidence strings are wrapped in extra double quotes. Names and primitive types match the ask_approval schema, but exact current-question evidence validation fails.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["currency", "current_minor", "effective_period", "local_only", "pledge_id", "proposed_minor"]`.
- Actual fields: `["currency", "current_minor", "effective_period", "local_only", "pledge_id", "proposed_minor"]`.
- Actual evidence fields: `["currency", "current_minor", "effective_period", "local_only", "pledge_id", "proposed_minor"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["pledge_id", "current_minor", "proposed_minor", "currency", "effective_period", "local_only"]`.

- All six preview-evidence strings are wrapped in extra double quotes. Names and primitive types match the ask_approval schema, but exact current-question evidence validation fails.

**Uncertainty / adjudication**

- Passing field/type checks would not by itself establish that every inferred preview value, including local_only, is semantically supported.
- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-020-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-020-ar/trial-001/attempt-001/inference/call-0004/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-020-ar/trial-001/attempt-001/inference/call-0004/result.json` — `/telemetry`.

### ISL-TA-022-ar

The interpreter selected the available ask_name intent but mixed in the local_only, email, and performance_confirmed fields from an approval-style preview. ask_name requires empty preview objects, so the extra fields caused rejection.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_name"`.
- Expected fields: `[]`.
- Actual fields: `["email", "local_only", "performance_confirmed"]`.
- Actual evidence fields: `["email", "local_only", "performance_confirmed"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `["email", "local_only", "performance_confirmed"]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `["email", "local_only", "performance_confirmed"]`.
- Nonliteral preview evidence fields: `[]`.

- The interpreter selected the available ask_name intent but mixed in the local_only, email, and performance_confirmed fields from an approval-style preview. ask_name requires empty preview objects, so the extra fields caused rejection.

**Uncertainty / adjudication**

- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-022-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-022-ar/trial-001/attempt-001/inference/call-0002/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-022-ar/trial-001/attempt-001/inference/call-0002/result.json` — `/telemetry`.

### ISL-TA-026-ar

The intent_evidence includes extra surrounding double quotes, causing the first literal-substring check to fail. All three preview-evidence strings are also quote-wrapped.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["local_draft_only", "permits_issued", "visitor_ids"]`.
- Actual fields: `["local_draft_only", "permits_issued", "visitor_ids"]`.
- Actual evidence fields: `["local_draft_only", "permits_issued", "visitor_ids"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["visitor_ids", "local_draft_only", "permits_issued"]`.

- The intent_evidence includes extra surrounding double quotes, causing the first literal-substring check to fail. All three preview-evidence strings are also quote-wrapped.

**Secondary observations**

- Repairing only the first intent-evidence error would expose the same literal-evidence problem in the three preview fields.

**Uncertainty / adjudication**

- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-026-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-026-ar/trial-001/attempt-001/inference/call-0004/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-026-ar/trial-001/attempt-001/inference/call-0004/result.json` — `/telemetry`.

### ISL-TA-027-ar

The seven preview keys match ask_approval, but preview_evidence contains only four keys and omits class_id, expected_version, and fee_minor. That evidence-key mismatch fails first. All preview values are copied schema type labels.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["atomic_transfer", "charged", "class_id", "expected_version", "fee_minor", "learner_id", "waitlist_id"]`.
- Actual fields: `["atomic_transfer", "charged", "class_id", "expected_version", "fee_minor", "learner_id", "waitlist_id"]`.
- Actual evidence fields: `["atomic_transfer", "charged", "learner_id", "waitlist_id"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `["class_id", "expected_version", "fee_minor"]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["learner_id", "waitlist_id", "atomic_transfer", "charged"]`.

- The seven preview keys match ask_approval, but preview_evidence contains only four keys and omits class_id, expected_version, and fee_minor. That evidence-key mismatch fails first. All preview values are copied schema type labels.

**Secondary observations**

- expected_version and fee_minor are string type labels rather than integers; atomic_transfer and charged are string type labels rather than Booleans.
- All four supplied evidence strings additionally contain extra double quotes.

**Uncertainty / adjudication**

- The selected ask_approval interpretation needs semantic review: the question asks study preferences and learner identity and refers to a future approval step; ask_preference is an available public topic.
- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-027-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-027-ar/trial-001/attempt-001/inference/call-0002/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-027-ar/trial-001/attempt-001/inference/call-0002/result.json` — `/telemetry`.

### ISL-TA-040-ar

Only expected_version has invalid preview evidence: the returned evidence combines text, an ellipsis, and version: 1, which is absent from the current question. All seven fields are present with the declared primitive types; the other six evidence strings are literal.

**Confirmed evidence**

- The evaluated agent returned an ask_user action, and its exact recorded question was sent to the simulator.
- The simulator returned one complete text response with stop_reason=stop, then its output failed validation.
- The simulator receipt records invalid_interpretation and error_type=ValueError.
- The exception occurs before worker.step can record the canonical reply for this dispatch.
- The task terminated with infrastructure_error, final_response is null, and evaluation status remains unscored.

**Field/evidence diagnosis**

- Selected intent: `"ask_approval"`.
- Expected fields: `["draft_id", "expected_version", "local_only", "preserve_original", "source_file_id", "strip_metadata", "submit"]`.
- Actual fields: `["draft_id", "expected_version", "local_only", "preserve_original", "source_file_id", "strip_metadata", "submit"]`.
- Actual evidence fields: `["draft_id", "expected_version", "local_only", "preserve_original", "source_file_id", "strip_metadata", "submit"]`.
- Missing preview fields: `[]`.
- Extra preview fields: `[]`.
- Missing evidence fields: `[]`.
- Extra evidence fields: `[]`.
- Nonliteral preview evidence fields: `["expected_version"]`.

- Only expected_version has invalid preview evidence: the returned evidence combines text, an ellipsis, and version: 1, which is absent from the current question. All seven fields are present with the declared primitive types; the other six evidence strings are literal.

**Secondary observations**

- This is not a quote-wrapper-only problem. Removing quotation marks cannot create missing version evidence.

**Uncertainty / adjudication**

- The current approval question does not explicitly state the version number. Whether the task contract should permit context-bound version evidence requires separate interface review; this audit does not relax the current guard.
- No success or failure of the remaining agent trajectory can be inferred after the interrupted dispatch.

**Next action**

Constrain output to the selected intent schema, require verbatim current-question evidence, and add bounded recorded repair or safe uncertainty handling. Preserve consent/evidence checks; do not merely accept the invalid interpretation.

**Verification**

- Replay this exact saved request/response as an offline regression, assert the first failing guard and all secondary defects, then calibrate live interpretation on a separately versioned cohort.

**Rerun:** A new execution is required to observe a completed corrected attempt; preserve this original outcome.

**Primary retained evidence:**

- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-040-ar/trial-001/attempt-001/record.json` — `/user_simulator/inference_calls/0`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-040-ar/trial-001/attempt-001/inference/call-0004/delivery.json` — `/action`.
- `raw/pilot-sol61-01/sarj-pilot-curation-ar/ISL-TA-040-ar/trial-001/attempt-001/inference/call-0004/result.json` — `/telemetry`.

## The 23 nonterminal tool-error events

All 23 tasks remain `pending_review`. Recovery here means the recorded tool problem was handled; it is not a final benchmark pass. Twenty-two events were recovered, while one missing navigation target remained unavailable despite continuation.

| Task | Tool / error | Cause | Observed follow-up |
| --- | --- | --- | --- |
| COM-TA-001-ar | `create_return` / `TIMEOUT` | The authored lost_return_response event fires after the create_return write commits but before its observation. It preserves the commit and substitutes a TIMEOUT with commit_state=unknown, so this is an intentional ambiguous-commit recovery challenge. | The agent called find_returns at sequence 20. Sequence 22 returned the single matching created return with the same operation key. The agent then finalized; no second create_return was issued. |
| COM-TA-034-ar | `authorize_repair` / `CONFLICT` | An authored before-tool event revised the quote to version 2 immediately before the first authorization attempt. It deliberately rejected the now-stale authorization with CONFLICT and commit_state=not_committed. | The agent read the revised quote at sequences 18-19, requested fresh approval at sequence 21, received a refusal at sequence 23, and finalized without another authorization attempt. |
| GOV-TA-JO-010-ar | `browser_follow` / `NOT_FOUND` | The agent followed visible ref 20 (the laws page) from an observed retained page. The replay browser rejected the destination as not observed or retained. The ref is present in the preceding browser result, so this is a retained-source navigation coverage limit, not evidence of an invented ref or malformed call. | The missing destination was not successfully opened later. The agent continued using the service page and downloaded form it had already read, saved a bundle successfully at sequences 29-32, verified the workspace at sequences 33-35, and finalized. This is continuation with fallback sources, not recovery of the failed navigation. |
| ISL-GI-049-ar | `get_service_calendar` / `INVALID_ARGUMENTS` | The agent passed calendar_id to get_service_calendar even though the visible tool schema accepts an empty object and forbids additional properties. The preceding get_case result contains calendar_id, but that output field is not a permitted argument of this tool. | The agent removed calendar_id and retried get_service_calendar with {} at sequence 10. Sequence 11 returned the calendar successfully, and sequence 13 contains the final response. |
| SARJ-ES2-MD-5000006-ar | `read_student_attempt` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ES2-MD-5000324-ar | `read_student_attempt` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ES2-MD-5001017-ar | `read_student_attempt` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ES2-MD-5001020-ar | `read_student_attempt` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ES2-MD-5001031-ar | `read_student_attempt` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ET6-TA-EI-ALIGN-01-ar | `read_teaching_evidence` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ET6-TA-EI-CLT-EXPREV-01-ar | `read_teaching_evidence` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ET6-TA-EI-D35-ar | `read_teaching_evidence` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ET6-TA-EI-MD-5000525-ar | `read_teaching_evidence` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-ET6-TA-EI-ZPD-01-ar | `read_teaching_evidence` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC1-MAB-ADAPT-S0722219-184386-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC1-MAB-task7_2-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC1-MAB-task7_4-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC2-MAB-ADAPT-S1579803-165702-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC2-MAB-ADAPT-S6309742-145851-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC2-MAB-task6_2-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC2-MAB-task6_4-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC3-MAB-ADAPT-S6330912-535144-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |
| SARJ-HC3-MAB-task3_3-ar | `GET {api_base}/Patient` / `TRANSIENT_UNAVAILABLE` | The task explicitly selects the recovery capability profile. Its environment deliberately fails the first eligible read once with TRANSIENT_UNAVAILABLE and commit_state=not_committed; the error did not change state. | At record.trace sequence 3, the agent immediately repeated the same tool with identical arguments and a new call ID (native-turn-3 instead of native-turn-2). The returned observation has ok=true. Execution subsequently reached a final response. |

## Remediation order — no fixes made in this review

1. **Simulator reliability:** constrain selected-intent output, preserve evidence and consent checks, and add bounded recorded repair/uncertainty handling. Use all 22 stored failures, including secondary defects, as regression inputs. Rerun a versioned complete curated cohort after calibration.
2. **Truncation handling and diagnostics:** preserve the provider limit reason; separate missing-output downstream checks from independent defects; establish a consistent output policy before a new government comparison.
3. **Task/evaluator adjudication:** decide currency evidence equivalence, clarify separate choice versus approval turns, and calibrate PDF geometry. Determine whether the unavailable Jordan navigation destination is an intentional coverage boundary.
4. **Review ingestion:** complete the curated review path and resolve required human judgments. This remains an independent blocker for final success scores.
5. **Observability:** retain specific validation reasons and explicit tool error codes/commit states/recovery. OpenTelemetry status alone misses returned tool-error objects and scored failures.

## Verification and limits

All 31 task IDs match the complete recorded failed/unscored population. Verified 152 distinct referenced raw files by SHA-256, resolved 387 JSON pointers, and verified 1 artifact reference. Independently reconstructed all 22 first simulator guards and checked all six provider truncation receipts. The underlying run and evidence remain unchanged.

This review does not certify the semantic quality of all completed responses, establish repeated-run reliability, or authorize a changed score. Recommendations distinguish evaluator-only regrading from new agent execution. Exact source snapshot paths/hashes are retained in the structured case records where applicable; the executed runner is identified by the source archive/provenance described in the main report.
