# Implemented architecture

The [current benchmark](DOMAIN_BENCHMARK.md) has 200 underlying agent cases and 200 active Arabic versions: 100 education and 100 healthcare. The complete 500-case workflow pool and English source/translation reference material are preserved. [benchmark.current.json](../benchmark.current.json) selects it; framework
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
| `integrations/interactive500/` | Reused source-bound hybrid user and guarded FHIR sessions |
| `integrations/teacharena/` | Pinned LMS tools, source runtime and structural/process grading |
| `integrations/education_workflows/` | Preserved 500-workflow source pack; the current registry selects 200 unchanged cases, with education tools/state grading and scoped consent |
| `integrations/capabilities/` | Preserved clinical and supplemental LMS correction/recovery hooks |
| `runtime/state_trace.py` | Lossless LMS state-delta storage and verification |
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

The `sarj-agent500-ar` source pack still contains 200 source-backed education workspaces and 300 clinical workflows. Current configs explicitly select 200 of those unchanged identities, 100 per domain, with a strict `assessment_mode`. The pack name identifies the preserved pool, not the active sample count. Selection rejects non-agent modes and duplicate versions. Original education conversations and the 30 extra S2 LMS cases remain preserved explicit views. See [education source/adaptation details](EDUCATION_WORKFLOWS.md) and [agent scoring](AGENT_BENCHMARK.md). The separate independent harness project is not imported or modified.

The framework supports QA, conversation and agent workflows. ES2 saves a bounded learner feedback artifact; ET6 saves an evidence-cited private teaching action plan. Both retrieve real source case evidence, bind approval to the whole draft, commit one publication and verify its receipt. HC1–HC3 retain patient clarification, verification and guarded FHIR workflows. Temporary failures and clinical corrections remain labelled Sarj perturbations. Patient appointment coverage is still outside this core.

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
