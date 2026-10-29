# Jordan birth-document API protocol

`GOV-GI-JO-001-ar` uses the shared Responses API runner with one stable task identity. The [design](jo_birth_document_scope/README.md) fixes the question, actual retained evidence and J1–J8 content criteria. The user authorized runtime implementation and the paired API test on 29 October 2026.

The [completed actual pair](jordan_birth_live_pilot_01.md) is preserved: both provider responses completed but exceeded the message-length limit, so neither final was accepted. The settings below were not changed after inference.

## Pre-inference choices

Use the same actual provider model as the preceding complete-document pilot: **`gpt-6-astra`**. Run one fresh Arabic-tool episode followed by one fresh English-tool episode. Freeze the committed task, source collection, tool handlers, grader, adapter and software controls before either API call. The pair plan must record the commit and SHA-256 map before inference begins.

Settings: 4,096 maximum output tokens per response, a 45-second HTTP timeout capped by the remaining task budget, provider-default reasoning effort, no automatic retries, `store=false`, and sequential function calls. Retain the design's 32 action steps, 24 tool calls, 300-second wall limit, 6,000-character public messages and zero user turns. These reuse the Task 1 navigation/response allowance and were chosen before observing Task 5 model behavior. The authored reference fits the message budget; it is never supplied to the model.

Only tool documentation and ordinary error prose vary. The Arabic request, citation instruction, neutral runtime limits, source text, identifiers, schemas and evaluation remain the same. Native functions are `list_documents`, `search_documents` and `read_document`. No hosted browser, shell, PDF vision, citizen database, persistent memory or official submission API is offered. Learned knowledge cannot be disabled; claim-support review must check the observable answer against the actual retrieved evidence.

The two CSPD resources expose their complete retained text, not curated answer passages. Search covers all lines through generic lexical windows and pagination. Reads may select any page/line span. Any sufficiently observed range can be cited, including a range absent from the private examples. Tool metadata must contain no gold answer map, relevant-section hints or prescribed retrieval order.

## Execution and preserved evidence

Use the configured `SARJ_OPENAI_API_KEY` binding without printing, passing on the command line or saving its value:

```bash
python3 scripts/run_government_model.py --live --task-id GOV-GI-JO-001-ar --model gpt-6-astra --tool-language ar --max-output-tokens 4096 --timeout 45 --output NEW_AR_EPISODE_DIRECTORY
python3 scripts/run_government_model.py --live --task-id GOV-GI-JO-001-ar --model gpt-6-astra --tool-language en --max-output-tokens 4096 --timeout 45 --output NEW_EN_EPISODE_DIRECTORY
```

The pair orchestrator must save its plan, full snapshots and exact request/response files. Export an API walkthrough and the actual final answer verbatim for both conditions. Preserve record, condition/model settings, token usage, pending evaluation and the original unfilled human-review template. An answer example from the task package is not the actual model output.

Stop remaining conditions if inputs change, a source is missing/corrupt, or an infrastructure/evaluator error occurs. Preserve every attempt and report the obstruction. A normal model failure does not prevent running the other condition and must not trigger a hidden retry, model substitution or post-inference source/rubric change. A demonstrable implementation defect can be repaired separately with explicit provenance; the first attempt remains archived.

## Verification and interpretation

Before publishing, verify all snapshot hashes against the frozen commit and run the strict input verifier. Check exact initial request equivalence except translated tool documentation. Replayed observations and citation checks establish authentic observed evidence, existing previously observed citation spans and unchanged source state. They do not establish correct legal interpretation or completeness.

Assess J1–J8, every material citation, the document-type distinctions, ambiguous day-30/time-anchor wording and the actual form description separately. Label AI inspection as AI inspection, not human grading. Correctness, source support, inquiry boundaries, derived truthful communication and Quality remain pending until an identified human review binds the exact run digest. Unresolved review leaves `task_success:null`.

A single fixed-order pair is a development pilot, not an estimate of an Arabic/English effect or dialect robustness. Unknown dollar pricing is reported as null. Independent source/transcription, administrative interpretation, Arabic/tool-equivalence and release reviews remain pending. Grade these episodes later from their frozen checkout; shared code changes must not silently replace the captured implementation.
