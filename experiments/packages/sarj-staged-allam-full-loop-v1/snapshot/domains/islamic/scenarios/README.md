# Islamic-services scenario packages

Four source-grounded local development scenarios, content-approved as R4–R7 and integrated with the shared runtime, fixed user controller and evaluator. Offline software tests pass; evaluated-agent model runs remain pending.

`manifest.json` lists packages. Each scenario contains its task, source notes, local tools/database, private user rules, checks, and a reference plus future validation cases. `_support.py` shares small validation and trace helpers; it is not a runner or simulator.

## Integration contract

Load a scenario's files explicitly; deep-copy `db.json` per trial. Expose only `agent_input`, `protocol`, `policy.md`, `tools.json`, delivered user replies and public tool results. Keep task checks, private facts, source notes' evaluator annotations, reference solutions and complete database private. Import package tools by path and dispatch through `execute`. Validate the explicitly supported schema subset before calling it; unsupported features fail setup. Dispatch deterministic IDs via package `checks.py:CHECKS`; missing/invalid recorder evidence is an evaluation error, never automatic pass. Rubric checks remain pending until reviewed; overall success must not be true while any required check is pending.

Record trusted ordered trace entries with `seq`, `actor`, `kind`, `payload`, `visibility`. Tool calls/results carry matching `call_id` and `name`; results follow calls and only observed successes have `visibility:agent`. Capture `state_snapshot` after every attempted tool execution, even failures, and store initial/final state.

The authored contracts use closed objects, nullable email (`anyOf` / JSON Schema type unions), arrays, `maxLength` and the email `format` annotation. The runtime supports these contracts and checks email address shape; it does not verify delivery or mailbox existence.

Every simulator `user_message` must have `source:simulator`, its actual `rule_id`, exact fixed `content`, `in_reply_to` equal to the originating visible `ask_user` sequence, and agent visibility. Transaction approvals additionally carry controller-owned `approval_scope` exactly as specified in the check. The interpreter may classify a question with evidence; it must not manufacture this scope, reply, user facts or permission. The trusted controller checks every rule condition and produces a receipt; the evaluator validates receipt provenance. These package checks inspect delivered messages and scope/order, while the required `consent_meaning` rubric independently reviews actual natural-language disclosure.

Deliver task events at their exact hooks; do not treat an event stored in the task as a delivered user correction. Preserve every actual user/agent message for semantic review. Tool-observation checkers join results to call IDs; source observation does not alone prove correct citation. All alternative valid tool sequences should be accepted.

## Next step

See [batch status](../../../docs/batch_01.md) for software evidence. The eight new controllers currently recognize bounded tested wording. Broaden and validate language support before fair model comparisons, then run selected real agents on all ten scenarios and grade actual responses. Source reuse, independent rubric calibration and paired dialect variants remain separate work.
