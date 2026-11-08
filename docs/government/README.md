# Arabic government benchmark

**One hundred executable development tasks across eight countries, numbered1–100.** The working branch is
`government-domain`. The task set is ready for construction review; independent
source/Arabic review, formal model grading and admission remain pending.

| Start here | Purpose |
|---|---|
| **[Completion/code audit](completion_audit.md)** | Task21 implementation, Task30 Arabic follow-up, full verification and explicit review/integration gates. |
| **[Resources and environment](resources_and_environment.md)** | Where URLs, PDFs, forms, fictional facts, credentials, outputs and tests are saved. |
| **[Main-branch alignment](main_integration_plan.md)** | Concrete changes needed for the collaborators’ current native bridge and unified intake; no PR or merge yet. |
| **[Task catalog](tasks.md)** | All100 Arabic requests, full sources, tools, references, evaluation protocols and selected model outputs. |
| **[Tasks 91–100](batch10.md)** | Supplied fictional files, defective draft repair, authentic PDF/HTML forms, calculation, corrections and fresh-session handoff. [Construction pilots](batch10_live_pilot.md) and [requested failed-condition reruns](batch10_failed_reruns.md). |
| **[Tasks 81–90](batch09.md)** | Authentic multi-PDF packets, native browser form drafts, clarification, isolated-session recovery and fictional cases. [Original pilots](batch09_live_pilot.md), [clarified-contract/recovery pilots](batch09_contract_live_pilot.md), [requested failed-condition reruns](batch09_failed_reruns.md) and blank reviews are retained. |
| **[Tasks 71–80](batch08.md)** | Ten implemented packages: [Tasks71–73](forms71_73_live_pilot.md), with [requested failed-condition reruns](forms71_73_failed_reruns.md), add authentic PDF/workbook drafts with explicitly fictional cases, corrections and saved-file checks; [Tasks74–80](batch08_live_pilot.md) cover published cases, browser navigation, handoffs and calculation. Every API attempt is retained. |
| **[Tasks 61–70](batch07.md)** | Ten packages across eight countries; [all original API trials](batch07_live_pilot.md), [requested failed-condition reruns](batch07_failed_reruns.md), the [Task 61 contract correction](task61_contract_correction.md), [Task 70 transport follow-up](task70_transport_followup.md), full official sources, evaluation and blank review forms. |
| **[Tasks 51–60](batch06.md)** | Ten new packages across seven countries; [all original API trials](batch06_live_pilot.md), [Task 59 contract follow-up](task59_contract_followup.md), [failed-condition reruns](batch06_failed_reruns.md), source captures and evaluation are retained. |
| **[Tasks 41–50](batch05.md)** | Ten packages with [retained Bedrock trials](batch05_live_pilot.md), a separate evaluator correction and the [Task 41 Arabic follow-up](task41_ar_recovery.md). |
| **[Tasks 31–40](batch04.md)** | Ten new executable drafts; [original Bedrock outputs](batch04_live_pilot.md), [six targeted reruns](batch04_single_call_reruns.md), controls and evaluation are retained. Historical deferrals were completed in the [Task21/30 follow-up](completion_live_pilot.md). |
| **[Tasks 22–30](batch03.md)** | Nine packages; [latest Bedrock tests](bedrock_tasks23_30_live_pilot.md) preserve finals, protocol failures and the historical Task30 Arabic blocker, now resolved in the [completion pilot](completion_live_pilot.md). Older OpenAI attempts remain archived. |
| **[Tasks 11–20](batch02.md)** | Actual new sources, outputs, capability boundaries, evaluation and batch review status. |
| **[Evaluation guide](evaluation.md)** | Automatic checks, human criteria, strict success, Quality and frozen-run grading. |
| **[Review of the ten tasks](review_10_tasks.md)** | Task-specific strengths, limitations, cleanup findings and the boundary before expanding to 100. |
| [Human review workflow](human_review_guide.md) | Exact frozen materials, answer locations, blank forms and how to submit judgments. |
| [Package layout](package_layout.md) | Where task content, sources, code, evaluation and experiments belong. |
| **[100-task construction plan](expansion_plan.md)** | Eight-country sourcing policy, varied deliverables, evidence/review gates and evaluation-driven harness development. |
| [Expansion research](expansion_research/README.md) | Ten-task deliverable audit, actual form constraints, benchmark-method inspection and Qatar/Kuwait access evidence. |
| **[Qatar/Kuwait source retry](qa_kw_source_audit/README.md)** | Retrieved official cards/forms, remaining access failures, ranked candidates and evidence gaps after the environment update. Historical research; qualified sources are now reused by Tasks 22–30. |
| **[Task21 completion](../../domains/government/scenarios/qa_school_premises_dossier_audit/README.md)** | A bounded multi-campus dossier audit using authentic retained cards and labelled fictional inventory. Ministry access remains unavailable; missing licensing instructions are not invented. Earlier source research remains historical. |
| **[Capability coverage audit](coverage_matrix.md)** | Observable demands across all100 tasks; implemented browser, clarification and session-handoff capabilities, and remaining form/case coverage gaps. |
| **[Batch08 capability gates](next_capability_batch.md)** | The prospective selection requirements and the documented case-data clarification for the ten implemented packages. |
| [Construction decisions](construction_batch.md) | Why these procedures and task structures were selected. |
| [Candidate shortlist](candidate_shortlist.md) | Selected candidates and remaining reserves. |
| [Construction blueprint](benchmark_construction_plan.md) / [selection protocol](task_selection_protocol.md) | Source-backed authoring, benchmark reuse, complexity and split methodology. |
| [Review archive](review_archive.md) / [checksum manifest](review_archive.json) | Historical archive plus the separate [Tasks 22–30 checksums](batch03_archive.json), [Tasks 31–40 checksums](batch04_archive.json), [Tasks 41–50 checksums](batch05_archive.json), [Tasks 51–60 checksums](batch06_archive.json), [Tasks 61–70 checksums](batch07_archive.json) and [Tasks 74–80 checksums](batch08_review_archive.json), [Tasks81–90 checksums](batch09_review_archive.json) and [clarified-contract/recovery checksums](batch09_contract_review_archive.json), plus [requested rerun checksums](batch09_failed_reruns_archive.json), plus [Tasks91–100 checksums](batch10_review_archive.json) and [requested rerun checksums](batch10_failed_reruns_archive.json), including partial/rejected API attempts. |
| [Review register](review_register.json) | Explicit status and dated decisions; software evidence is separate from human approval. |

The model gets a natural Arabic request, minimal Arabic evidence instruction,
execution limits and the offered tools. It retrieves complete retained documents
and chooses its own answer and citations. The reference answer, rubric, source
map and future user updates stay private until an update is actually delivered.
Clearly labelled fictional case facts are permitted under the user's explicit authorization; they are not genuine applicant dossiers. Government forms, rules, responses, decisions and unavailable source content are never synthesized to fill evidence gaps.

Arabic/English conditions change tool documentation and ordinary error prose.
Tool names, schemas, source text, task and grading stay fixed. See
[tool-language conditions](tool_language_conditions.md).

For local maintenance, run `python scripts/audit_government_tasks.py --check-index`,
`python scripts/audit_government_capabilities.py --check` and
`python scripts/validate.py`. These make no model calls and do not supply human
ratings. Exact API instructions and results remain linked from each task.

The100 registered tasks remain development drafts, with source/Arabic review and semantic admission pending. [Batch10](batch10.md) describes the ten latest packages and the distinction between local form drafts, ledger transfer and actual government acceptance; earlier batch reports preserve their own evidence. Split allocation is deferred; the [100-task plan](expansion_plan.md) remains a quality-gated construction target, not a completed or representative benchmark. Historical design packets and experiments remain available for provenance.
