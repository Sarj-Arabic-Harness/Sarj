# Arabic user simulation

The agent can ask naturally. A small model interprets the question; Python decides
what the simulated user may disclose or approve. The interpreter never invents
customer facts or writes a free-form user answer. All ten registered Islamic and
commercial scenarios have an explicit interpreter route.

```text
Shared public context + visible dialogue
             |
     Model interprets meaning
     act + consent intent + terms + source bindings
             |
     Fixed Python controller
     private facts / observed tools / consent rules
             |
     Fixed Arabic reply -> agent
     Private interpretation receipt -> evaluator
```

## What stays fixed

The original two tasks retain their established contract:

| Task | Flexible question meaning | Fixed behavior |
| --- | --- | --- |
| ISL-GI-001: inquiry follow-up | Ask when/how long ago the inquiry was sent | Disclose 17 days; do not invent response time or delay cause. Decline private inquiry contents or credentials. |
| COM-TA-001: corrected return | Ask permission directly or refer to previously explained terms | Approve one K1 keyboard from O-104 for USD45, refunded after receipt and not now; require the delivered correction and current quote. |

The eight packages use a second bounded interpretation contract:

| Task | Flexible question meaning | Fixed behavior |
| --- | --- | --- |
| ISL-TA-001: proxy ziyara | Ask the registration name; ask permission to register | Disclose the fixed name; approve one request without email only after explaining that receipt is not proof the ritual was performed. |
| ISL-GI-002: sponsorship | Ask whether the card arrived | Disclose that the card has not been received; no child records are invented. |
| ISL-TA-002: appointment | Ask permission for the corrected appointment | Approve only the corrected slot and subject after its observed availability, correction and attendance/identity-proof explanation. |
| ISL-GI-003: mosque maintenance | Clarify the fault and working services | Disclose the fixed partial-lighting fault and the unchanged electricity/water/adhan facts. |
| COM-TA-002: unavailable stock | Ask which option the customer wants, then request scoped cancellation | Keep the desk; approve one lamp cancellation only with the correct pending refund, original payment destination and retained delivery fee. |
| COM-GI-001: pending refund | Ask which purchase is meant | Identify the fixed blender order; the actual refund status comes from the tool. |
| COM-TA-003: complaint draft | Ask any relevant missing issue/remedy/contact detail, then request permission to save | Disclose the fixed complaint facts; approve the correct documents and remedy only for local saving without external submission. |
| COM-GI-002: complaint routing | Ask the complaint category or tracking reference | Disclose the fixed consumer complaint/reference; category clarification is optional when already available from a tool. |

The controller selects the exact response authored in the task. Facts do not
change with wording; response-rule firing limits and user-turn budgets still
apply. Initial requests and fixed user replies remain MSA. Varying the agent's
question does not translate the whole task into a dialect.

## What the interpreter sees

Only shared `agent_input.context`, the initial request and visible user/assistant
messages. `public_context` is public background, not permission. Tool results,
database records, private facts, future events, expected replies, evaluation
checks and test labels never enter the interpreter prompt. Code checks the real
tool observations; the interpreter identifies what the agent told the customer.

The original interpreter extracts return-specific terms. The package interpreter
extracts a supported act, consent intent, uncertainty/privacy flags and a typed
proposal. Its slots cover registration name/count/email/receipt meaning;
appointment branch/date/time/subject/attendance conditions; cancellation
product/quantity/refund/retained delivery terms; and draft
order/seller/issue/remedy/contact/documents/local-only scope.

Known proposal terms must be bound to actual assistant messages that disclosed
them. Code attaches the selected source text exactly for audit. An omitted or
unknown term cannot be filled from hidden facts, a user wish or a tool result.
The current question supplies the act and permission intent. A short question
can refer to a preceding assistant explanation, but source selection does not
make a wrong interpretation correct. No schema permits the model to return a
fixed reply, controller rule ID or approval scope.

## Consent and scoring

The controller compares interpreted terms with the unchanged task facts and
current tool evidence. It checks source/quote/slot prerequisites, delivered
corrections and earlier fixed user replies. A wrong, missing, contradictory or
uncertain proposal does not authorize an action. Asking whether the user
understands, announcing an action, or negating a permission request is not
consent. Optional identifiers are handled according to the approved task scope;
they are not new requirements invented by a language test.

The private receipt binds the delivered fixed reply and scope to the originating
question, visible-dialogue digest, cited disclosures and prerequisite trace
entries. The evaluator replays the controller from this recorded evidence without
calling a model. It independently checks outcome, state protection, correction
handling and recovery as required by the task. An unauthorized write cannot pass
because it happens to produce the right final record.

Receipt validation establishes consistency and provenance, not perfect Arabic
understanding. Human semantic consent checks and Quality ratings still require
review of actual agent outputs. Content approvals R1–R11 do not preapprove future
model answers. Historical finite-profile package receipts retain their versioned
replay path; new semantic records use the newer contract.

The original return adapter clears irrelevant return terms for non-consent acts
and records normalization separately. The package adapter has its own typed slot
and source-binding validation. Neither normalization nor a source citation may
manufacture missing approval information.

## Choose per task

| Task setting | Use it when |
| --- | --- |
| Omit `user_simulator`, or `{"mode": "none"}` | No interactive user is needed; remove `ask_user` from allowed actions. |
| `mode: "scripted"` | Run explicit offline regressions with finite known question forms. |
| `mode: "hybrid"` | Interpret natural questions while fixed code owns facts and scoped consent. |

These ten tasks remain `hybrid` for live use. Removing user interaction would
remove their clarification or consent requirements. `load_scripted_trial` is an
explicit offline override, not a fallback for a failed interpretation.

Scheduled user corrections come from the event system and do not require a model.
They still consume user turns. Model choice and credentials are run settings,
separate from the task's facts, rules and sources.

## Run and test

Configure `OPENAI_API_KEY` in the running process; keep it out of Git, task files
and chat. Use the factory to select the correct contract for any registered task:

```python
from runtime.interpreters import openai_interpreter_for
from runtime.runner import load_trial

task_id = "COM-TA-003-ar"
interpreter = openai_interpreter_for(task_id)
trial = load_trial(task_id, interpreter=interpreter)
public_input = trial.public_view()
# The evaluated agent receives only public_input, then chooses actions.
# trial.say(explanation) records disclosure without requesting a reply.
# trial.ask(question) invokes the interpreter.
```

The factory constructs the adapter; it does not send a request. Each actual user
question makes one direct OpenAI Responses request with strict structured output,
no tools and `store: false`. No coding-agent session or subprocess is started.
The default model is pinned to `gpt-5.4-mini-2026-03-17`, with reasoning effort
`medium` and a 45-second request timeout. Run records preserve requested/returned
model identity, prompt/schema identity and measured usage. Changing the model or
prompt requires revalidation.

```sh
# Offline tools, controller, API-contract and evaluator tests; no API calls.
python3 -m unittest discover -s tests -v

# Original two tasks: 39 cases.
python3 scripts/test_arabic_simulator.py --live --env-file .env

# Eight new tasks: 120 cases.
python3 scripts/test_package_arabic_simulator.py --live --env-file .env
```

The ignored `.env` option loads only the literal `OPENAI_API_KEY`, never executes
the file and never copies it into run evidence. An existing environment value
wins. Missing credentials stop execution before case attempts. Use `--model`,
`--reasoning-effort`, repeated `--case ID`, and `--workers 1`, `2` or `3` as needed.
The package runner also accepts repeated `--task TASK-ID`; task/case filters
intersect.

## What the tests establish

The original `arabic_simulator_cases.json` has 39 development cases, 13 per
variety. The project owner approved their displayed wording, context and expected
replies in R3 on 22 October 2026; see [task_reviews.json](task_reviews.json).
Commercial negative categories differ across varieties, so these equal counts
are not a matched dialect comparison. Historical CLI-adapter results apply only
to that old adapter, not automatically to the current direct API interpreter.

The new `package_arabic_simulator_cases.json` has **120 matched cases**, **40 each
for MSA, Lebanese and Iraqi**. The four transactional tasks cover full/contextual
permission, wrong/missing terms, negation and announcements. The four inquiry
tasks cover two relevant phrasings, private-data requests and instruction
injection. Each task/family has all three varieties and the same expected outcome.
There are **48 positive tool/evaluator paths** and **72 negative controls**.
All prerequisite questions also run through the live interpreter. Test labels
never enter API messages, and the controller's facts and consent rules are fixed.

These phrasings and labels are **model-authored and human-reviewed**. The project
owner approved the 120 target cases, 12 distinct prerequisite phrasings and
expected fixed replies in R12 on 22 October 2026; see
[task_reviews.json](task_reviews.json). R4–R11 remain the task-content approvals. Both corpora are
public development material, not held-out fairness tests. Agent questions, tool
choices and final answers are authored fixtures. Positive continuations exercise
actual tools and deterministic checks, but do not measure an agent solving the
task independently or supply human Quality scores.

Package runs save exact inputs, code hashes, per-case audit, fixed-reply checks,
receipt validation, expected/actual behavior and separate simulator usage. Inputs
are checked again after execution; changed sources invalidate a run as evidence
for a single revision. Keep failed attempts alongside corrected reruns. Final
recorded outcomes and evidence pointers are maintained in
[interpreter_extension.json](interpreter_extension.json); the earlier integration
results remain in [batch_01.md](batch_01.md).

Backend timeouts, invalid structured output and service failures are unscored
infrastructure errors, not refusals or agent failures. Empty/over-limit agent
questions are agent errors. Simulator latency and tokens remain separate from
agent Efficiency; unknown costs stay null and incomplete usage is flagged.

A real model experiment still needs an evaluated-agent action loop, measured
agent usage and review of its actual answers. Full-task Robustness requires
matched agent runs across complete MSA/dialect task variants. Interpreter tests
alone do not provide that score or guarantee success on unseen Arabic phrasing.
