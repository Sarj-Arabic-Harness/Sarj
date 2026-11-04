# Design notes

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Current guides: [running](../../guides/running.md), [reviewing](../../guides/reviewing.md), [extending](../../guides/extending.md), and [architecture](../../RUNTIME_AND_BENCHMARKS.md). The previous root README is retained in `history/`. Older reports keep their original scope/date.


| File | What to read it for |
| --- | --- |
| [Coverage correction and current selection](coverage_correction_report.md) | Expanded thin task types first, then selected 2,199 cases across 22 families; 1,345 runnable English QA cases, source/selection reasoning, privacy boundaries and verification. |
| [Implemented source expansion](source_expansion_report.md) | 823 pinned English source cases, 15 mapped families, 332 executable QA cases, per-family readiness, source reuse, translation handoff and actual verification. |
| [Import-first task inventory](import_first_task_inventory.md) | Selected ES2/ET1/HP1/HC1 families, released source pools, new appointment candidates, import readiness and remaining source gaps. |
| [Published verification snapshot](verification_results.json) | Shareable test counts, historical run stages, controls and final per-case failures; raw traces stay local. |
| [Simulator fixes and two-case rerun](simulator_fix_report.md) | Latest follow-up: frozen-dialogue regressions, real hybrid positive/negative controls, and remaining model failures. |
| [Hybrid fix and 21-case rerun](hybrid_rerun_report.md) | Latest real API rerun, exact-question diagnostics, per-case model versus simulator attribution and verification. |
| [Original end-to-end execution report](end_to_end_test_report.md) | Initial real API runs, CLI execution, regressions fixed and the original 21 failures. |
| [Ready-to-use operating guide](READY_TO_USE.md) | Current implemented commands, models, packs, simulators, team bridge, existing controllers and review/reporting workflow. |
| [Framework readiness report](framework_readiness_report.md) | Compact verified implementation/status report, all-pack artifacts and remaining human/empirical validation. |
| [24 October architecture assessment](modular_framework_architecture.md) | Historical design rationale and source comparison before the 25 October implementation; use the operating guide for current capabilities. |
| [Benchmark corpus guide](../../../benchmark/README.md) | Run and inspect the expanded 48-case education/healthcare development corpus. |
| [Benchmark datasheet](../../../benchmark/DATASHEET.md) | Sample cases, source import accounting, languages, coverage and review status. |
| [Benchmark build report](benchmark_v1_report.md) | Compact inventory, engineering verification and remaining review/integration work. |
| [Adversarial task audit](../../../benchmark/AUDIT.md) | Task-selection rationale, actual defects fixed, counterfactual stress results and remaining release gates. |
| [Complete benchmark inspection](../../../benchmark/INSPECTION.md) | Exact requests, original English drafts, starting values, provenance, gold outcomes and grading for every new case. |
| [authoring.md](../../authoring.md) | Construct and review samples across domains, types and abilities; define five axes and matched dialect variants. |
| [evaluation.md](../../evaluation.md) | Separate Utility, Quality, Efficiency, Safety and Robustness from strict task success; apply the three-part Quality rubric. |
| [task_inventory.md](task_inventory.md) | Draft task families for the four confirmed roles, primary sources, reuse status and proposed first cases. |
| [pilot_tasks.md](pilot_tasks.md) | Entry point for the four selected task definitions and their shared grading/reuse contract. |
| [Pilot data schema and test inspection](Sarj_Benchmark_Data_Schema_and_Test_Inspection.docx) | Earlier Word snapshot of the four pilots and five legacy examples; the expanded corpus is documented separately above. |
| [pilot_education.md](pilot_education.md) | Exact ES2 and ET1 requests, synthetic inputs, tools, outcomes, graders and source mappings. |
| [pilot_healthcare.md](pilot_healthcare.md) | Exact HP1 and HC1 requests, synthetic inputs, tools, outcomes, graders and source mappings. |
| [repository_activity.md](repository_activity.md) | Read-only snapshot of collaborator commits, branch ancestry, PR/issue/CI activity and overlap. |
| [benchmark_basis.md](benchmark_basis.md) | Trace the design recommendations to the ten reviewed benchmarks. |
| [local_pilot_report.md](local_pilot_report.md) | Compact implementation, source reuse, verification and remaining review gates. |

The [local pilot](../../../pilot/README.md) implements the selected four cases. The [runtime](../../../runtime/README.md) and [evaluation](../../../evaluation/README.md) folders distinguish this supported subset from future capabilities.

The template and commercial example use `0.5-draft`. The other four domain examples remain `0.4-draft` pending migration. The shared [Quality rubric](../../../evaluation/quality_rubric.json) is review guidance, and an MSA baseline alone does not provide a dialect Robustness score.

[Shared tool contract](../../TOOL_INTERFACE.md) documents source-preserving normalization; [hosted execution](../../HOSTED_BENCHMARK.md) explains the bounded API-only run and accounting.
