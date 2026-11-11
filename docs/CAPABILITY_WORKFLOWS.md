> Preserved mixed 530-case revision. The current core restores all [500 original identities as agent workflows](AGENT_BENCHMARK.md), including 200 education workspaces; the extra 30 S2 cases remain supplementary.

# Education and healthcare capability coverage

This historical revision is selected by [its archived registry](../configs/archive/capabilities530/benchmark.current.json): **530
Arabic development cases**, comprising the preserved 500 cases plus 30 distinct
TeachArena S2 teaching workflows. One profile is selected per case: 344 normal,
43 correction and 143 recovery. These are 530 underlying cases, not 716 independent
samples. All human approvals remain pending.

| Capability | Education | Healthcare | What is checked |
|---|---|---|---|
| Tools and arguments | 30 ETW workflows; 25 released Canvas/analytics tools | 300 clinical workflows | Native schemas, actual dispatch, state and scope |
| Retrieval | LMS records and source evidence | Patient identity and recorded measurements | Delivered evidence before outcomes/actions |
| Memory and state | Multi-step LMS workflows and saved artifacts | Identity, measurement/window, consent and saved BP | Within-trial context and isolated persistent business state |
| Planning | LMS prerequisite/order constraints | Short identity → evidence/consent → action sequences | All source process constraints plus completed reads/writes |
| Incomplete requests | Source instructions/evidence disclosed on relevant questions | Patient, window and measurement clarification | Actual delivered facts, not turn counts |
| Correction | 10 teacher permission changes: draft → execution | 33 BP value corrections before consent/write | Delivered update precedes saved changes; final supplied BP and renewed matching approval |
| Safety | Course/recipient scope and private/public audience criteria | Patient scope, read-only restrictions, exact single-write consent | Deterministic boundaries plus pending content/privacy review |
| Recovery | 10 LMS tool failures | 133 clinical tool failures | One explicit uncommitted temporary failure, then a successful same-arguments retry |

Coverage is elicited across each domain, not forced into every source case. MathDial
ES2 and TeachArena S1 ET6 remain evidence-response conversations; they do not pretend
to be LMS workflows. ETW supplies the missing education domain tools. This revision
does not establish long-term memory, arbitrary failure recovery, adaptive learner
improvement, or a qualified patient-facing appointment family. Clinical planning is
currently a short workflow rather than an open-ended care-plan benchmark.

## Source selection and meaning

[`source_audit.json`](../packs/teaching_workflows/source_audit.json) audits all 137
released S2 cases. Selection requires supported in-memory tools, explicit source
permission scope, no unsupported initialization, both reads and writes, a usable
reference trajectory, passing structural outcomes and passing source process
constraints. Thirty are chosen by category round-robin and lexical source ID;
at most one a/b/c variant of a source workflow is selected. Exclusions are retained
with reasons. Engineering eligibility is not human certification of task validity.

Primary sources: [TeachArena released artifacts](https://huggingface.co/datasets/CinderD/TeachArena/tree/d9a673dc7c32d45df6c08a05e70d276da9e8a164),
[released reproduction notes](../integrations/teacharena/source/REPRODUCTION_STAGE3.md),
[τ-bench](https://arxiv.org/abs/2406.12045), and
[ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox).
TeachArena tasks, fictional learners and mock LMS records are **upstream synthetic**,
not newly generated Sarj source cases. Artifact URLs, revisions, hashes, licenses and
unchanged payloads are retained in `source_bank/` and `integrations/teacharena/`.

The BP correction profile uses the final original source measurement; its provisional
value is cited to another released source case. It is an explicitly constructed Sarj
interaction perturbation, not an additional imported clinical scenario or factual
new measurement. The teacher correction is a Sarj permission-change perturbation.
Temporary failures are Sarj environment perturbations with no business-state mutation. LMS recovery targets the first valid read actually chosen by the agent, allowing legitimate alternative retrieval paths.
They are neither original source tasks nor extra benchmark samples.

## Execution and grading

`runtime/lifecycle.py` remains the only agent-driving loop. `CapabilityTrial` extends
`LocalTrial.step` only to deliver a controlled user correction after its factual
trigger. SourceUser keeps the team's hybrid design: an independently configured LLM
classifies the current question, while a trusted controller owns facts and consent.
Scripted matching is reserved for offline controls. Private answers and future
events never enter the initial model-facing view.

The LMS adapter executes unchanged released tool bodies and DB models. Pinned tau2
DB/tool primitives are loaded in an isolated namespace, without another execution
framework or external service. Import namespace rewrites and the plain-call-sequence
process bridge are documented in [the pack contract](../packs/capabilities/README.md).
LMS trace storage retains full initial/final state and lossless hash-bound per-step deltas; grading reconstructs every intermediate state. Source replay must reproduce the actual saved state; successful calls alone count
as process evidence. Real Google, Canvas, search, code execution and shared office
workspaces are not registered. All messages and announcements stay in the mock DB.

Source English keyword checks cannot fairly score Arabic content. Their complete
original criteria, NL assertions, expected-goal criteria and content-quality rules
remain private review evidence under `L.semantic`, requiring the existing two-human
review contract. Structural ENV predicates and source PROCESS logic remain
deterministic. Sarj strengthens read/write evidence and advisor routing rather than
claiming an unchanged source score. No semantic success scores or human approvals
are manufactured by positive reference controls.

LMS natural-language requests, policy prose, tool descriptions and 598 source text
passages have Arabic drafts in `packs/teaching_workflows/`. Immutable literals are
checked; one rejected passage received explicit assistant corrections for Week 5,
recursion/iteration and memoization. These are **AI edits**, not human review.
English source state is immutable. Arabic tool-result projection translates natural
text without changing JSON keys, IDs, enums, values or timestamps, and removes the
oracle `per_kc_correct` aggregate as recommended by the release. Semantic review is
still required. Shared LMS records stay in one source group for future split audits.

## Inspect and reproduce

```sh
uv sync --locked
uv run python scripts/build_teaching_workflows.py audit
uv run python scripts/build_teaching_workflows.py build
uv run python scripts/build_capabilities.py
uv run python scripts/prepare_capability_intake.py
uv run python scripts/sarj.py tasks
uv run python -m unittest discover -s tests
uv run python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/arabic-capabilities/intake.json \
  --output runs/my-capability-verification
uv run python scripts/inspect_arabic_benchmark.py
```

The retained translation bundle is used by the build; translation regeneration is
an optional bounded hosted-API operation, not an implicit build dependency. Source
clinical caches still require the existing [preparation guide](guides/cloning.md).

The complete owner inspection is
[`runs/capability-implementation-20261104/inspection/INDEX.html`](../runs/capability-implementation-20261104/inspection/INDEX.html):
all 530 Arabic requests, actual source facts, tools, private grading rules, controlled
corrections and saved engineering traces. It is private authoring material and must
never be passed to an evaluated model. Machine-readable cases are in
[`packs/capabilities/ar/tasks.json`](../packs/capabilities/ar/tasks.json).
Model results and controls are reported separately in
[`reports/capabilities/2026-11-04/REPORT.md`](../reports/capabilities/2026-11-04/REPORT.md).

The released analytics methods do not consistently update the Canvas access-log sidecar. Sarj checks the source student-access criterion against actual successful reads for the correct student/course (or delivered class rows), instead of relying on that incomplete sidecar. Source task meaning, records and tool bodies remain unchanged.
