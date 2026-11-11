# Trusted integrations

[benchmark.current.json](../benchmark.current.json) selects the current 500-case
benchmark. Integrations adapt packs/backends to the existing shared lifecycle;
none defines a separate outer model-driving loop.

| Integration | Role |
| --- | --- |
| [expanded100/](expanded100/README.md) | Current 500-case aggregate and family views |
| [curated/](curated/README.md) | Original source-backed checks and scoped FHIR snapshot handler |
| [native_engine/](native_engine/README.md) | Preserved current team/government source tree |
| [government_engine/](government_engine/README.md) | 100 government tasks, both tool languages and retained artifacts |
| [team_engine/](team_engine/README.md) | Shared session bridge and isolated native worker |
| [tutoring/](tutoring/README.md) | Authored controlled-learner engineering fixture |
| [inspect_ai/](inspect_ai/README.md) | Inspect solver/scorer integration |
| [coverage/](coverage/README.md), [source_qa/](source_qa/README.md) | Retained source/staging adapters |

Native state, event ordering, permissions, graders and frozen experiment packages
remain authoritative. The bridge preserves contracts rather than translating
native tasks into the clinical schema. See [architecture](../docs/RUNTIME_AND_BENCHMARKS.md)
and [running](../docs/BENCHMARK.md).

Adding a benchmark: use [the shared intake and opt-in registration workflow](../docs/BENCHMARK_ADDING.md). Human approval remains pending; registration never changes the default cohort.
