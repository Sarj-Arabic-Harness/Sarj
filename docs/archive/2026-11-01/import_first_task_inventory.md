# Import-first task inventory

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Reviewed 25 October 2026. This is the source-availability assessment made before implementation. The subsequent [implemented expansion report](source_expansion_report.md) is authoritative for current imports and runnable counts. This assessment's original selection was **ES2, ET1, HP1 and HC1**; the user subsequently authorized expanding both families and cases.

An imported task can itself contain synthetic records or simulated students. Record those origins explicitly. Translation preparation does not establish Arabic equivalence or compatibility with Sarj's runner.

## Availability labels

- **Released:** source instances are available for translation preparation; selection, artifact-specific terms and review still apply.
- **Environment:** released instances exist, but their state, tools and evaluation environment must accompany them.
- **Examples/generator:** a framework or seed distribution is available; this is not a large fixed task dataset.
- **Gap:** no matching released instance was verified for the exact proposed family.

The family IDs below are Sarj planning labels, not the source benchmarks' taxonomies. A selected family does not mean every source task or subtype has been selected or imported.

## Families and our selection

| Role | ID | Task family | Selected | Source route and availability |
| --- | --- | --- | --- | --- |
| Student | ES1 | Adapt an explanation to a learner's specific confusion | No | **Released:** [TutorBench](https://huggingface.co/datasets/tutorbench/tutorbench), adaptive-explanation cases and sample-specific rubrics. |
| Student | ES2 | Check work, identify the first error and give a bounded hint | **Yes** | **Released:** [MathDial](https://aclanthology.org/2023.findings-emnlp.372/), [MathTutorBench](https://github.com/eth-lre/mathtutorbench/tree/6faed173ec2bef55cb899b2a3e0f93982f9cb176), and TutorBench feedback/hint cases. Only MathDial content is imported into Sarj today. |
| Student | ES3 | Coding, repair after test feedback, execution/output reasoning | No | **Released + execution setup:** [LiveCodeBench](https://livecodebench.github.io/). This evaluates code capabilities; an educational assistance policy would be an explicit Sarj adaptation. |
| Student | ES4 | Source-grounded history, geography, philosophy or sociology inquiry | No | **Gap:** the inspected TutorBench release covers STEM; a matching humanities source packet and task set have not been verified. |
| Teacher | ET1 | Assess submissions, grade where authorized, provide justified feedback | **Yes** | **Environment:** [TeachArena workflows](https://huggingface.co/datasets/CinderD/TeachArena/blob/d9a673dc7c32d45df6c08a05e70d276da9e8a164/tasks/stage2_teaching_workflows.json), including CE/GR/RD task families. Existing Sarj ET1 implements feedback drafts, not this full source workflow. |
| Teacher | ET2 | Design or revise assessments, questions, answer keys and rubrics | No | **Environment:** TeachArena AD, EXAM-REV and DOC examples. |
| Teacher | ET3 | Diagnose learning gaps; create targeted practice and revise teaching material | No | **Environment:** TeachArena AT, LW, MM, QS and related workflow examples. |
| Teacher | ET4 | Send scoped student/advisor communications and class announcements | No | **Environment:** TeachArena COMM, ARC and related tasks, including privacy-sensitive audience selection. |
| Patient | HP1 | Book, look up, cancel or reschedule an appointment | **Yes** | **Released + environment/modality adaptation:** [Cekura appointments](https://huggingface.co/datasets/cekura/s2s-agent-bench), 59 source scenarios. [PatientAgentBench sample](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/data/sample_benchmark.json) has one scheduling example among 20 overall examples. |
| Patient | HP2 | Update authorized contact information, pharmacy or primary-care provider | No | **Examples/generator:** [PatientAgentBench](https://github.com/amazon-science/PatientAgentBench/tree/c9bfa1b57253d731582cb64da4e9dfe6fe633f15) has profile tools and seed categories; no matching profile-update instance occurs in the inspected 20-case sample. |
| Patient | HP3 | Explain permitted appointment details and non-clinical preparation | No | **Released candidate:** Cekura AS18 covers appointment details and non-clinical preparation. This supports a bounded administrative explanation task; it does not establish a general clinic-approved medical-instruction benchmark. |
| Clinic staff | HC1 | Resolve patient identity; retrieve the requested latest recorded value | **Yes** | **Environment:** [MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/data/medagentbench/test_data_v2.json), task1 (identity), task4 (time-bounded latest value), task7 (latest value). |
| Clinic staff | HC2 | Filter records by time and calculate a requested aggregate | No | **Environment:** MedAgentBench task6, plus [FHIR-AgentBench](https://github.com/glee4810/FHIR-AgentBench) evidence-linked query data. The required EHR/FHIR data and environment are separate dependencies. |
| Clinic staff | HC3 | Record an already supplied measurement with the correct patient/unit/time | No | **Environment:** MedAgentBench task3. Preserving the source evaluation versus adding actual persisted-write checks must be explicitly documented. |

Further clinic-administration candidates are **prior authorization, appeals/denials and durable-medical-equipment order processing** from [HealthAdminBench](https://arxiv.org/abs/2604.09937). Its paper describes 135 tasks and four GUI environments. These are unselected new families; detailed release, license and local-runtime inspection remains to be done. They are not translation-only additions to the current tool interface.

## Source pools and actual task types

### Student support

- **MathDial:** the pinned `data/train.jsonl` contains 2,262 records. Sarj currently retains eight unchanged English rows, uses six problems/attempts in twelve paired role instances, and holds two source rows as reserves. Origin: human teacher conversations with LLM-simulated student attempts; GSM8K problem ancestry. See [the existing import manifest](../../../benchmark/sources/mathdial_import_manifest.json).
- **MathTutorBench:** seven core tasks: problem solving, Socratic questioning, student-solution correctness, mistake location, mistake correction, scaffolding generation and pedagogy following; the inspected configuration also exposes hard variants for the last two. The pinned `mathdial_bridge.json` has 1,150 entries, already recorded in [the inspected-artifact inventory](../../../benchmark/sources/inspected_artifacts.json). That bridge is one component, not the total number of independent benchmark tasks. Its MathDial overlap must not be counted as new independent content.
- **TutorBench:** the public sample has **30 records**, across adaptive explanations, assessment/feedback and active-learning/hint support, with sample-specific rubrics and some image inputs. The paper's 1,490 cases are not the size of the inspected public download. Subjects listed in the card are biology, chemistry, physics, statistics, calculus and computer science. [Dataset card](https://huggingface.co/datasets/tutorbench/tutorbench/blob/2fbfd33b5aae7ea2cfc8e46832fea78911bc4b7b/README.md), [paper](https://arxiv.org/html/2510.02663v1).

### Teacher workflows

[TeachArena](https://huggingface.co/datasets/CinderD/TeachArena/tree/d9a673dc7c32d45df6c08a05e70d276da9e8a164) releases **354 tasks**: 100 situated-tutoring dialogues, 117 pedagogical-judgment tasks and 137 teaching workflows. The environment is an upstream synthetic LMS. The workflow file was reread and its SHA-256 matches the earlier inspection: `93fdf6abeb8326a1aefbf29c502e616774267b7ed939eaa23770ec8920b18582`.

Available workflow examples span code/proof grading and feedback, exam and rubric design, historical quiz analysis, at-risk identification, targeted practice, intervention evaluation, slide/deck revision, source-grounded teaching updates, student/advisor messages, class announcements and grade-analysis workbooks. These descriptive groupings are our labels from the task instructions, not an assertion that every entry's optional `task_type` field is populated.

Important source-preservation example: **CE-01** tests factorial implementations, submits grades and contacts the weakest student. Translating a problem and saving a feedback draft alone would change that workflow. A faithful imported CE-01 pack needs its tests, grade permissions, LMS state and evaluator. The current ET1 pack is an original narrower adaptation, not an unchanged imported CE-01.

### Patient workflows

**Cekura** has **59 appointment scenarios** and 23 Medicare scenarios. The inspected appointment card exposes source IDs, English caller profiles/instructions, expected outcomes and expected tool calls. Examples include AS1 booking, AS2 cancellation, AS3 rescheduling, AS4 lookup, AS6 lookup failure, AS7 unavailable dates, AS8 booking failure, AS9 corrected dates and AS18 non-clinical preparation. [Dataset](https://huggingface.co/datasets/cekura/s2s-agent-bench), [source methodology](https://github.com/cekura-ai/cekura-bench).

This is a vendor-published voice benchmark; peer-reviewed validation was not established in this inspection. Text-compatible workflow content can be selected for a separately labeled Sarj adaptation. Audio interruptions, accents, silence and transport-failure cases cannot be counted as equivalent text-only evaluations. Source scoring uses the Cekura platform; local grading/environment parity has not been reproduced.

**PatientAgentBench** declares an on-demand synthetic scenario generator rather than a fixed canonical dataset. Its pinned repository nonetheless ships **20 released example entries** with stories/profiles. Direct inspection found exactly one `provider_access_schedule` and one `provider_access_referral_request`; the remainder concern symptoms, pain, emergencies, mental health, treatment, prevention, lifestyle or medication. The file does not include a frozen appointment-availability table or per-entry deterministic outcome key. Do not describe all 20 as appointment samples. [Example file](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/data/sample_benchmark.json), [generator distribution](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/data/default_benchmark_seed.json), [paper](https://arxiv.org/abs/2607.25485).

The seed categories cover booking/rescheduling/cancellation/referrals, profile changes, prescription workflows and health concerns. Those category names are generation options, not counts of released independent cases. The clinical categories are not selected by Sarj's current administrative task scope.

### Staff EHR tasks

The inspected [MedAgentBench task file](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/data/medagentbench/test_data_v2.json) contains **300 tasks, 30 in each of ten numbered categories**:

| Source category | Task type | Sarj selection |
| --- | --- | --- |
| task1 | Identify a patient from name/date of birth, including absent-patient handling | **HC1 family selected** |
| task2 | Calculate patient age under a fixed clock | Not selected |
| task3 | Record a supplied blood-pressure measurement | HC3 candidate |
| task4 | Find a recent laboratory measurement within a time window | **HC1 family selected** |
| task5 | Check a laboratory result and conditionally order treatment | Not selected; clinical action |
| task6 | Calculate a time-windowed measurement average | HC2 candidate |
| task7 | Retrieve a latest recorded measurement | **HC1 family selected** |
| task8 | Place a supplied specialist referral | Not selected |
| task9 | Conditional treatment plus follow-up laboratory order | Not selected; clinical action |
| task10 | Retrieve a result/date and conditionally order a follow-up test | Not selected; mixed retrieval/action |

These source category mappings do not mean those 300 cases are imported. Preserving source lab tests, units, timestamps, record identifiers and patient grouping is essential; replacing all source laboratory tasks with newly generated body-weight tasks would be another synthetic adaptation. Original Docker/FHIR setup and the separately supplied reference evaluator are integration dependencies. [Source setup](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/README.md).

## Import order and controls

1. Expand **ES2** from source tasks in MathDial/MathTutorBench and compatible TutorBench sample rows, retaining original work and source rubrics/labels where available.
2. Expand **ET1** with an actual TeachArena environment pack, keeping source actions and evaluation semantics. Do not silently relabel new feedback-draft wrappers as imported workflows.
3. Expand **HC1** from the released MedAgentBench identity and retrieval categories, using source-consistent EHR state rather than newly invented records.
4. Prepare a **HP1** shortlist from text-compatible Cekura appointment cases; treat its platform/environment adaptation and vendor provenance explicitly. PatientAgentBench's one released scheduling example can supplement it but is not a large source pool.

Keep the current 36 original Sarj synthetic rows as labeled construction/regression material during this selection phase; do not quietly count them as imported cases or delete them before a replacement is validated. Imported source-pool counts above are not additions to Sarj's current 48 cases.

Before promotion, retain source ID/revision/hash, original English, upstream origin, translated components, fixtures, tools, permission boundaries, source scoring criteria and reviewed local grading changes. Preserve IDs, math, units and machine-readable codes unless a separately recorded localization requires a change. Group reused problems/patients across roles and future splits. Arabic translation, domain meaning and grader equivalence need review.

## Artifact terms to record

- MathDial: pinned GitHub declaration CC BY-SA 4.0 differs from its Hugging Face card; the existing import records the discrepancy and retains source notices.
- MathTutorBench: the inspected README's CC BY 4.0 badge and CC BY-SA 4.0 footer differ. Check component-specific declarations before importing further material; do not treat the badge as a blanket permission decision.
- TutorBench sample and PatientAgentBench: declared CC BY-NC 4.0 in their inspected releases.
- TeachArena dataset: declared CC BY 4.0.
- Cekura scenario dataset: declared CC BY 4.0; repository code has separate MIT terms and an individually licensed provider example.
- MedAgentBench repository: MIT; external EHR data and the separately distributed reference evaluator need their own provenance/terms checks.

This inventory records the research step. Its tables describe availability and the original selection, rather than current implementation totals. The [expansion report](source_expansion_report.md) records what was subsequently imported and executed; translations still require review.
