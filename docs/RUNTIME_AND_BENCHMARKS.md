# Implemented architecture

The [current benchmark](BENCHMARK.md) has 500 underlying cases and 1,000 EN/AR
versions. [benchmark.current.json](../benchmark.current.json) selects it; framework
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
| `integrations/expanded100/` | Current 500-case view reusing curated state and grading |
| `integrations/curated/` | Scoped source-backed FHIR snapshots and existing checks |
| `integrations/team_engine/` | Session adapter to the pinned native worker |
| `integrations/native_engine/source/` | Preserved team/government implementation and frozen packages |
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

## Packs and modes

Current paired pack IDs are `sarj-expanded100-ar` and `sarj-expanded100-en`.
Their five family views contain 100 cases per family/language. Aggregate and
family views share canonical execution keys, so aliases cannot double-count a
version. Selecting both languages produces 1,000 versions of 500 underlying cases.

The framework supports QA, conversation and agent workflows. The selected ES2/ET6
cases are supplied-evidence QA; HC1–HC3 are narrow EHR workflows. Conversation
support is demonstrated by engineering fixtures; those are not validated learner
benchmark samples. Patient appointment coverage remains outside this cohort.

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
