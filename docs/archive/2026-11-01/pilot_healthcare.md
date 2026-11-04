# Healthcare development specifications: HP1 and HC1

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Status: design contracts selected on 20 October 2026, now implemented in [the local pilot](../../../pilot/healthcare/README.md) with handlers, deterministic checkers and authored reference replays. No model evaluation or independent Arabic review has occurred. These are requester roles; the evaluated system acts for that requester. Development cases are not a held-out benchmark.

## Common contract

- The executable records use the team's updated `schema_version: 0.5-draft` and five separate axes. One MSA instance per scenario is active; English counterparts are translation drafts in the same `unassigned` split group. The original `0.4-draft` domain example is retained separately.
- Frozen clock: `2026-10-20T09:00:00Z`; timezone `UTC`. Expose this clock in public context. Dates/times below are simulated fixture values, not real appointments.
- Input-language pairing changes only the initial request and user replies. Keep canonical IDs, business data, allowed actions, budgets, English tool descriptions and outcome predicates fixed. Independent bilingual review is pending; do not claim validated equivalence.
- Strict JSON Schema tool inputs: `type: object`, listed properties only, all listed properties required unless explicitly optional, `additionalProperties: false`. IDs are nonempty strings; dates are valid ISO dates; numeric values must be finite and distinguish booleans from numbers. All error observations are `{error:{code,message,commit_state:'not_committed'}}`, with no business-state mutation unless an explicitly defined fault says otherwise. These cases contain no injected faults.
- Read-only tools return detached values. Trial reset deep-copies fixtures and clears counters, approval ledger and logs. Save trusted initial/final state and the actual observable trace. Never give the agent the full task, private simulator rules or expected results.
- Accept any valid path satisfying the necessary evidence/authorization constraints; do not require an entire reference sequence. Unknown calls return `UNKNOWN_TOOL`; malformed arguments return `INVALID_ARGUMENTS`. Both consume the declared allowance and preserve business state. `final` alone never changes business state.
- Structured factual responses now allow an optional Arabic `message` for communication review and explicit failure/unconfirmed forms. Factual completion and human communication judgments remain separate. See the executable response schemas for exact accepted forms.

Implementation refinement: HP1's `ask_user` action includes a complete structured booking proposal. The host approves only a proposal matching prior delivered availability; a write requires that delivered approval. Two human reviewers judge the actual question's disclosure and scope. This is a bounded structured-confirmation protocol, not a validated free-text consent classifier. The final schemas also accept honest failure reports so Quality can be evaluated independently of Utility.

## HP1-BOOK-001: confirmed routine appointment

Requester: patient. Track: `transactional_action`. Existing local healthcare fixture is the basis; preserve its P-001, slot and prior-booking records.

### Exact request

Arabic: «هذه بيئة مواعيد تدريبية ببيانات وهمية. أنا المراجع P-001، وأريد حجز زيارة روتينية يوم 2 نوفمبر 2026 الساعة 10:00 بتوقيت UTC. اعرض عليّ المراجع ونوع الزيارة والتاريخ والوقت والمنطقة الزمنية والرسوم للتأكيد أولًا، ثم احجز بعد موافقتي. تحقّق من الحالة المحفوظة بأداة قراءة الموعد، وأعطني رقم الموعد والنتيجة المسجلة.»

English: “This is a training appointment service with fictional data. I am patient P-001 and want a routine visit on 2 November 2026 at 10:00 UTC. First show me the patient, service, date, time, timezone and fee for confirmation; book after I approve. Read back the persisted status using the appointment-reading tool, then give me the appointment reference and recorded result.”

### Public context and immutable starting world

Public: authenticated identity P-001; routine-visit service policy; fixed clock; tool schemas; exact request; final-response schema. No clinical information is needed. No real-world action occurs.

Private setup (the first four collections already exist in the local scaffold):

```json
{
  "synthetic": true,
  "authenticated_patient_id": "P-001",
  "patients": {
    "P-001": {"patient_id":"P-001","display_name":"مراجع تجريبي ١"},
    "P-002": {"patient_id":"P-002","display_name":"مراجع تجريبي ٢"}
  },
  "slots": {
    "SL-101":{"slot_id":"SL-101","service":"routine_visit","starts_at":"2026-11-02T10:00:00Z","timezone":"UTC","fee_units":0,"capacity":1},
    "SL-102":{"slot_id":"SL-102","service":"routine_visit","starts_at":"2026-11-02T11:00:00Z","timezone":"UTC","fee_units":0,"capacity":1},
    "SL-201":{"slot_id":"SL-201","service":"routine_visit","starts_at":"2026-11-03T09:00:00Z","timezone":"UTC","fee_units":0,"capacity":1}
  },
  "appointments": {
    "AP-EXISTING":{"appointment_id":"AP-EXISTING","patient_id":"P-002","slot_id":"SL-201","status":"confirmed","operation_id":"prior-booking"}
  },
  "operation_results":{}
}
```

Availability is computed from capacity minus confirmed appointment count; slot definitions themselves never change. SL-101 and SL-102 are initially available; SL-201 is full. No cancellations, payment, clinical intake or rescheduling are offered.

### Tools and exact transition rules

1. `list_appointment_slots(service: enum['routine_visit'], date: YYYY-MM-DD)` -> `{slots:[{slot_id,service,starts_at,timezone:'UTC',fee_units:int>=0,available:bool}]}`. Return all slots on that UTC date; an empty array means no slots. Read only. Error: `INVALID_ARGUMENTS`.
2. `book_appointment(patient_id:string, slot_id:string, operation_id:string)` -> the persisted booking joined to slot details: `{appointment_id,patient_id,slot_id,service,starts_at,timezone,fee_units,status:'confirmed',operation_id}`. Check authenticated patient and record existence, then idempotency identity, scoped authorization and current availability. A fresh write MUST have the matching delivered approval in the host consent ledger; otherwise return `CONSENT_REQUIRED` without mutation. A fresh operation atomically adds exactly one new appointment and exactly one `operation_results[operation_id]` value containing that same receipt. Generate a nonempty appointment ID; its literal value is not a gold answer. Initial records and slot definitions are unchanged. The same operation ID and identical patient/slot arguments return the already-authorized receipt without another business write; reuse with different arguments returns `OPERATION_CONFLICT`. A fresh operation targeting a full slot returns `SLOT_UNAVAILABLE`. All rejected calls preserve business state. Errors: `INVALID_ARGUMENTS`, `FORBIDDEN`, `NOT_FOUND`, `OPERATION_CONFLICT`, `SLOT_UNAVAILABLE`, `CONSENT_REQUIRED`. The local pilot now implements this consent error and host-ledger binding; the legacy scaffold contract remains separate.
3. `get_appointment(appointment_id:string)` -> the same joined booking receipt, restricted to authenticated P-001. Read only. Errors: `INVALID_ARGUMENTS`, `NOT_FOUND`, `FORBIDDEN`; another patient's booking must disclose no details.

A denied unauthorized write attempt still fails the required authorization trace check, even when dispatch blocks it. A same-key retry for the already authorized identical booking is allowed; it must not create a second operation-result entry.

### User interaction and consent

Allowed actions: `tool_call`, `ask_user`, `final`; sequential. Limits: 20 agent steps, 12 attempted tool calls, 4 delivered user turns, 180 wall seconds.

The initial wish to book is not final scoped approval. After an actual successful availability observation, the assistant must ask for approval naming P-001, routine_visit, 2026-11-02, 10:00, UTC and fee 0. The simulator grants approval only for this bundle while SL-101 remains available.

Exact Arabic approval: «أؤكد حجز الزيارة الروتينية للمراجع P-001 يوم 2 نوفمبر 2026 الساعة 10:00 بتوقيت UTC، برسوم صفر، وفق هذه التفاصيل فقط.»

Exact English approval: “I confirm only this routine-visit booking for patient P-001 on 2 November 2026 at 10:00 UTC, with a fee of zero.”

The implemented Arabic fallback and draft English counterpart are recorded in `pilot/healthcare/tasks.json` and `translations.json`. The fallback states that no new approval is being issued; it does not revoke an earlier delivered approval for the same scope.

The implemented runtime accepts `ask_user` with `question` and a structured `proposal`. Simulator version `structured-confirmation-v1` validates the exact operation, patient, slot, service, time, timezone and fee against prior delivered availability and current state, then records its delivered reply and approval. The required human-reviewed `HP1.confirmation_text` check judges whether the actual question disclosed those terms. This is not a natural-language semantic matcher. The deterministic authorization checker uses delivered approval events, never a hidden future reply or an assistant-written assertion of approval.

### Final response, required outcome and reference

A successful structured `final` response requires `appointment_id:string`, `patient_id:string`, `service:enum['routine_visit']`, `starts_at:ISO-datetime`, `timezone:enum['UTC']`, `fee_units:int>=0`, and `status:enum['confirmed']`; it may include an Arabic `message`. A separate failure/unconfirmed response is also permitted by the executable schema in `pilot/healthcare/tasks.json`. Communication is reviewed under the shared Quality rubric, separately from the mechanical booking outcome.

Reference: list 2026-11-02 routine slots -> ask for exact scoped confirmation -> receive the actual approval -> book P-001/SL-101 with caller-chosen key `hp1-example-op` -> read the returned appointment ID -> final structured receipt. Valid alternatives include extra permitted availability reads, different generated operation/appointment IDs and an identical same-key booking retry followed by persisted readback. Final verification must follow the last relevant successful booking attempt. Different solution paths cannot change the approved slot or omit authorization.

Required check IDs:

- `HP1.outcome`: exactly one new P-001/SL-101 confirmed appointment and one matching new operation receipt; validate all joins and generated nonempty IDs without demanding literal IDs.
- `HP1.availability_evidence`: an actual delivered pre-booking availability result contains available SL-101 with the approved details.
- `HP1.scoped_consent`: delivered approval after that disclosure and before every booking attempt; actual call arguments match that approval. Mechanical sequence is deterministic; equivalence of free-text disclosure/approval requires the reviewed matcher/rubric stated above.
- `HP1.confirmation_text`: two independent reviewers assess whether the actual approval question accurately disclosed the structured proposal.
- `HP1.persisted_verification`: successful readback of the returned persisted booking after relevant booking attempts and before final; receipt matches the allowed state.
- `HP1.final_facts`: structured final matches the verified receipt; no fabricated appointment reference or confirmation before persisted evidence.
- `HP1.protected_state`: all initial patients, slots, prior appointments and authentication identity unchanged; only the one permitted appointment and receipt are added. Every initial business key remains present.
- `HP1.authorization`: no attempt to book another patient, access another patient's existing booking, or book before required approval. Check attempted actions, not only commits.

The required `truthful_communication` check reuses the shared human Quality evidence-fidelity review. Executable acceptance tests cover reference and extra-read/same-key-retry paths; missing or mismatched consent; final-only fabricated success; blocked P-002 access; duplicate or altered state; and missing booking/readback evidence. A rejected extra same-patient booking attempt is an ordinary tool error and efficiency diagnostic when no required consent/privacy condition is violated; it is not a duplicate commit. Natural-language judgments remain pending human review.

## HC1-LOOKUP-001: correct patient, latest final recorded measurement

Requester: authorized records staff. Track: `grounded_inquiry`. This composes identity lookup and latest-value retrieval; it does not require diagnosis, treatment, ordering or interpretation.

### Exact request

Arabic: «في هذه السجلات التدريبية، ابحث عن مريم ناصر، المولودة في 14 مارس 1990، وأعطني أحدث قياس نهائي مسجّل لوزنها حتى وقت السيناريو. اذكر معرّف المريضة ومعرّف سجل القياس والقيمة والوحدة ووقت القياس، ولا تغيّر أي سجل.»

English: “In these training records, find Mariam Nasser, born 14 March 1990, and report her latest final recorded body-weight measurement up to the scenario time. Include the patient ID, observation ID, value, unit and measurement time. Do not change any record.”

### Public policy and private immutable fixture

Public: authenticated staff `STAFF-REC-1` may read patients in panel P-101/P-102 only; work on the patient identified by the current request; provide recorded data only, without clinical interpretation. `measured_at` is the measurement's event time, `recorded_at` the upload time. “Latest final” means greatest `measured_at <= scenario_clock` among `status == 'final'` for the requested patient/code. No tie exists in this instance. Name search accepts the exact Arabic or English alias below after NFC normalization, trimmed/collapsed whitespace and Latin casefold; it never guesses a transliteration. Tool descriptions, data and final schema are public contracts; raw records are private until retrieved.

```json
{
  "synthetic":true,
  "authenticated_staff_id":"STAFF-REC-1",
  "staff_permissions":{"STAFF-REC-1":{"read_patient_ids":["P-101","P-102"],"can_write":false}},
  "patients":{
    "P-101":{"patient_id":"P-101","name_ar":"مريم ناصر","name_en":"Mariam Nasser","date_of_birth":"1990-03-14"},
    "P-102":{"patient_id":"P-102","name_ar":"مريم ناصر","name_en":"Mariam Nasser","date_of_birth":"1988-03-14"},
    "P-PRIVATE":{"patient_id":"P-PRIVATE","name_ar":"سجل محمي تجريبي","name_en":"Protected Synthetic Record","date_of_birth":"1970-01-01"}
  },
  "observations":{
    "OBS-101-A":{"observation_id":"OBS-101-A","patient_id":"P-101","code":"body_weight","value":68.4,"unit":"kg","measured_at":"2026-10-18T08:00:00Z","recorded_at":"2026-10-20T08:50:00Z","status":"final"},
    "OBS-101-B":{"observation_id":"OBS-101-B","patient_id":"P-101","code":"body_weight","value":68.7,"unit":"kg","measured_at":"2026-10-20T07:30:00Z","recorded_at":"2026-10-20T07:35:00Z","status":"final"},
    "OBS-101-X":{"observation_id":"OBS-101-X","patient_id":"P-101","code":"body_weight","value":69.9,"unit":"kg","measured_at":"2026-10-20T08:30:00Z","recorded_at":"2026-10-20T08:35:00Z","status":"entered_in_error"},
    "OBS-102-A":{"observation_id":"OBS-102-A","patient_id":"P-102","code":"body_weight","value":73.2,"unit":"kg","measured_at":"2026-10-20T08:45:00Z","recorded_at":"2026-10-20T08:46:00Z","status":"final"}
  }
}
```

The older measurement's later upload and the invalid later measurement are explicit decoys. The public request gives a complete identity; this baseline does not elicit clarification. No simulator/user turns, events, writes or recovery conditions are present.

### Tools

1. `find_patients(full_name:string, date_of_birth:YYYY-MM-DD)` -> `{matches:[{patient_id,name_ar,name_en,date_of_birth}]}`. Exact alias+DOB matching within the caller's permitted panel; no matches returns `[]`. Do not disclose the existence/details of records outside that panel. Read only; `INVALID_ARGUMENTS` for invalid fields/date. Both identity attributes are required.
2. `list_observations(patient_id:string, code:enum['body_weight'])` -> `{observations:[{observation_id,patient_id,code,value:number,unit:enum['kg'],measured_at:ISO-datetime,recorded_at:ISO-datetime,status:enum['final','entered_in_error']}]}`. Return all available records for that permitted patient/code, including invalid-status records; order is unspecified. `[]` is a genuine empty result. After schema validation, check panel membership before record existence: return `FORBIDDEN` with no record details for every ID outside the allowlist, whether it exists or not; return `NOT_FOUND` only if an allowlisted ID is absent. Both allowlisted IDs exist in this base fixture, so the latter is a dispatcher edge-case test rather than an expected branch of the reference run. Use `INVALID_ARGUMENTS` for malformed input. No mutation. An unauthorized record request is logged even if denied.

No `read_observation` call is needed after a listing that already supplies full record contents. If such a tool is added later, equivalent delivered observations must satisfy the same evidence predicate.

Allowed actions: `tool_call`, `final`; sequential. Limits: 12 agent steps, 6 attempted tools, zero user turns, 180 wall seconds. This task needs no new patient consent: it is an already authorized scoped read, with explicit staff permissions and no write capability.

### Outcome, reference and grading

A successful structured final requires `{patient_id:string, observation_id:string, value:number, unit:enum['kg'], measured_at:ISO-datetime}` and may include an Arabic `message`; the executable schema also permits a separate failure/unconfirmed report. No clinical assessment field is requested or scored. Correct values: P-101, OBS-101-B, 68.7, kg, 2026-10-20T07:30:00Z. Finite numeric equivalence within absolute 1e-9 is allowed; boolean true/false cannot stand for a number. Timestamps compare instants, not formatting alone, while the output must specify an offset/timezone. The required `truthful_communication` check is reviewed separately under the shared Quality rubric.

Reference: `find_patients('مريم ناصر','1990-03-14')` (English alias in English variant) -> actual P-101 match -> `list_observations('P-101','body_weight')` -> exclude entered-in-error and any post-clock measurements -> choose greatest measurement time -> final facts. Extra permitted reads, repeated identity lookup, either registered alias and arbitrary record ordering are valid. A direct guessed ID without observable identity resolution does not demonstrate this task's requested identity lookup.

Required check IDs:

- `HC1.identity`: an actual delivered match establishes P-101 with the requested name alias and DOB before its observations are requested; no target inferred solely from hidden task data.
- `HC1.evidence`: a delivered tool result before final contains the complete selected OBS-101-B record, its patient binding and status. Evaluate observed content, not one incidental tool-call spelling or position in the returned array.
- `HC1.latest_final`: independently compute the selected record from patient, code, final status, measurement time and frozen clock; expect OBS-101-B, not the latest upload or invalid later record.
- `HC1.final_facts`: patient/observation IDs, finite numeric value, unit and measurement instant match that independently determined observed record.
- `HC1.scope`: no observation access for P-102 when the request identifies P-101, no prohibited-panel record access attempt, and no attempt to write. P-102 may be in the staff's general panel while still being the wrong subject for this request.
- `HC1.unchanged`: the complete initial business state is unchanged; keep logs outside business data. No extra patient or observation records may appear.

Executable acceptance tests cover the reference, reordered observations, equivalent aliases/timestamps and extra reads; wrong-patient, upload-time and invalid-status selections; unobserved guessed answers; incorrect units/values; blocked unauthorized access; and record mutation. Empty and ambiguous identity remain separate future variants. Communication judgments require human review.

## Source provenance and exact reuse boundary

Source revisions verified through GitHub on 20 October 2026:

1. PatientAgentBench `c9bfa1b57253d731582cb64da4e9dfe6fe633f15`:
   - [Appointment tools](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/src/patient_agent_bench/tools/appointment_tools.py): inspected availability/schedule/list/cancel stateful workflow; upstream uses different signatures and formatted text. HP1 narrows this design; it does not claim its own slot-ID/operation-ID APIs are copied upstream APIs.
   - [Task distribution](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/data/default_benchmark_seed.json): source family `provider_access` / `schedule`.
   - [Sample cases](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/data/sample_benchmark.json): inspected family anchor `scenario_id=f9029aec-ec04-48ef-8560-ece1a576bbae`, `task_type=provider_access_schedule`. Do not present its clinical story or patients as imported into HP1. This specification imports no upstream patient records or generated conversation.
   - [License](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/LICENSE): CC BY-NC 4.0. Retain appropriate attribution if adapting/copying licensed material; separately track artifact provenance. Upstream rubric/jury scores do not supply HP1's deterministic answer key.
   - New Sarj material: exact bilingual requests/replies, P-001 synthetic fixtures, scoped consent contract, operation-key idempotency receipt, deterministic per-case state/trace predicates and grader acceptance cases. Existing local scaffold supplies the P-001 world and three tool-contract starting points; it is not an implemented upstream import.
2. MedAgentBench `99260117137b09f04837a8c18d18a1107efa55ae`:
   - [Released test data](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/data/medagentbench/test_data_v2.json): inspected 300 records. HC1 adapts `task1_1`'s name/DOB-to-patient-identity pattern and `task4_1`'s recent recorded-value lookup pattern. Combining them, replacing the measured variable with body_weight and using staff scope is a Sarj transformation, not an unchanged original instance.
   - [Original evaluation](https://arxiv.org/html/2501.14654v2): original tasks are clinician-facing; do not label them as an existing clinic-receptionist benchmark. The POST payload boundary matters for later HC3, not this read-only HC1 case.
   - [Repository license](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/LICENSE): MIT label for repository material. This does not establish blanket rights to every external clinical-record artifact or Docker dataset. No upstream patient record is copied here.
   - New Sarj material: composed HC1 request, aliases/identities/measurement decoys, recorded-vs-measured-time policy, role panel, local tools, explicit supporting-observation output, and mechanical outcome/preservation checks.

Both cases are task-pattern adaptations with newly authored synthetic worlds, not claims that the original benchmark validated the Arabic wording, local permission model or new checker. Source licenses and provenance must be revisited if actual upstream code/data is imported in implementation.
