# Implemented architecture

The [current benchmark](BENCHMARK.md) has 500 underlying cases and 500 active Arabic versions. English is preserved outside the active benchmark as source/translation reference material. [benchmark.current.json](../benchmark.current.json) selects it; framework
fixtures, native team/government scenarios and legacy corpora are separate populations.

```mermaid
flowchart TD
    P[Evaluation packs and run configuration] --> R[Experiment runner]
    R --> L[One shared trial lifecycle]
    A[Model or command agent adapter] <--> L
    L <--> S[Local session or native engine bridge]
    S <--> E[Scoped tools and isolated state]
    S <--> U[Optional controlled user and separate interpreter]
    S --> G[Outcome and process graders]
    G --> O[Traces, reports and pending human reviews]
```

| Component | Responsibility |
| --- | --- |
| `runtime/paths.py` | Current entry/config selection and explicit historical aliases |
| `runtime/experiments.py` | Selection, preflight, fresh repeated trials and provenance |
| `runtime/lifecycle.py` | The shared model-driving loop; no hidden action repair/replay |
| `runtime/adapters.py`, `native_tools.py` | Hosted/provider and external command agents; native action decoding |
| `runtime/runner.py:LocalTrial` | Local schema validation, state reset, dispatch and budgets |
| `runtime/packs.py` | Trusted pack interfaces and canonical execution identities |
| `integrations/interactive500/` | Current 500-case hybrid user controller and guarded FHIR sessions |
| `integrations/expanded100/` | Preserved source-task views and grading |
| `integrations/curated/` | Scoped source-backed FHIR snapshots and existing checks |
| `integrations/team_engine/` | Session adapter to the pinned native worker |
| `integrations/native_engine/source/` | Preserved team/government implementation and frozen packages |
| `integrations/government_engine/` | Opt-in 100-task government worker, source tree and session-handoff evidence |
| `runtime/simulators.py`, `learners.py` | Controlled optional users, facts and transitions |
| `evaluation/` and pack graders | Numeric/state/process checks and human semantic contracts |

Only public input, policies, tool schemas and delivered interaction reach the
agent. Private answers, starting-state internals, future simulator facts and
rubrics remain with the trusted session/grader. Tools enforce permissions and
record actual state changes. Every fresh trial resets state. A committed but
unobserved write is not replayed to invent evidence.

The shared loop invokes either `LocalTrial` or `TeamSession`. The native worker
stays in a separate process to avoid module collisions and retains original
state, event ordering, permissions and graders. This is interface integration;
it is not a rewrite or schema migration of Karnib's engine. Native/parity tests
and exact source hashes protect that boundary.

The [100-task government integration](GOVERNMENT_BENCHMARK.md) uses the same loop
and model adapters. Its trusted session can request a conversation reset while
keeping actual workspace files, trace accounting and budgets. The native-function
adapter then discards prior messages and pending function results; the JSON
adapter already uses only the supplied view. This does not change other packs'
conversation behavior.

## Packs and modes

The active pack is `sarj-interactive500-ar`: five family views, 100 Arabic cases per family. The previous `sarj-expanded100-ar` tasks remain preserved source references. `sarj-expanded100-en` remains an explicit source-reference pack. Aggregate and family views share canonical execution keys, so aliases cannot double-count a version. English diagnostics are reported separately from the 500 active Arabic cases.

The framework supports QA, conversation and agent workflows. The selected ES2/ET6 cases are source-evidence conversations. HC1–HC3 require user clarification, patient verification and EHR workflows; HC3 adds a scoped write confirmation. These are explicitly labelled Sarj interaction adaptations; simulator validity and dialogue semantics are pending human review. Separate learner engineering fixtures do not count as benchmark samples. Patient appointment coverage remains outside this cohort.

Optional scripted/hybrid users use explicit separate interpreter configuration.
In the controlled hybrid pattern, the model classifies visible dialogue while
authored rules control facts, replies, permissions and transitions. Reaching an
authored state does not establish actual learning or simulator realism. The
native pack retains its own supported simulation modes and review contract.

## Results and compatibility

Pack graders check delivered outcomes, required process and prohibited actions.
Education semantics and source/pair validity require genuine human review. Passing
controls or translation structure checks does not approve meaning. Records keep
execution kind, actual config, driver/backend IDs, traces, usage and code/source
hashes; reporting keeps errors, pending reviews and model performance distinct.

The previous 150-case configs and 48-case legacy corpus remain runnable under
[archived configurations](../configs/archive/README.md). Old CLI config paths
resolve explicitly to their relocated identical payloads. Current defaults never
select those older populations. Historical receipts and frozen native packages
are not reinterpreted as current runs. The [before-organization architecture](archive/2026-11-01/RUNTIME_AND_BENCHMARKS.before.md)
remains available with its original scope.
