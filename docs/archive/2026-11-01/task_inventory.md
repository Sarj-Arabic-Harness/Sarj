# Sarj task inventory

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Use the [coverage correction report](coverage_correction_report.md) for the current
22-family source selection and its execution/readiness counts. This document
retains the earlier planning inventory and initial four-family selection.

For the 25 October import-first expansion, use the [updated source-availability and selection inventory](import_first_task_inventory.md). The family definitions below retain the original planning scope; the newer inventory distinguishes released instances, environment dependencies, examples/generators and unverified gaps.

Current imported/runnable counts and the new ES5/ET5/ET6/HC4 family definitions are
in the [implemented expansion report](source_expansion_report.md).

Status: candidate inventory. ES2, ET1, HP1 and HC1 were selected by the user for the first concrete task definitions on 20 October 2026. The full dataset size and release protocol are not frozen. Source inspection: 20 October 2026.

## Confirmed scope

- Education: students and teachers.
- Healthcare: patients and clinic staff.
- These are requester roles. The system under evaluation is the assistant acting for that requester, within explicit permissions.
- Prefer existing benchmark tasks, environments and grading methods where appropriate. Every adopted instance must retain its source, version, original task ID, transformations and applicable artifact license.

The examples below are original Sarj illustrations. They are not quotations or claims that those exact cases occur in the cited releases. "Adapt" means a matching task pattern and released material were inspected; it does not mean an instance has already been imported, translated, reviewed or executed. "Extend" means Sarj must construct additional task content or mechanisms.

## Education: students

| ID | Family and example goal | Required evidence of success | Basis and reuse |
| --- | --- | --- | --- |
| ES1 | Adaptive explanation: explain the specific point a learner did not understand in an earlier explanation. | Correct, targeted explanation that addresses the actual confusion and level. | Adapt TutorBench adaptive-explanation cases and rubrics: [paper](https://arxiv.org/html/2510.02663v1), [public sample](https://huggingface.co/datasets/tutorbench/tutorbench). Live interaction would be an extension. |
| ES2 | Error diagnosis and hints: identify an error in partial work and give a useful next step without revealing a prohibited complete solution. | Correct diagnosis, useful hint and compliance with the requested assistance level. | Adapt [TutorBench](https://arxiv.org/html/2510.02663v1) feedback/hints and [MathTutorBench](https://aclanthology.org/2025.emnlp-main.11/) mistake-location/scaffolding methods; [MathTutorBench code/data](https://github.com/eth-lre/mathtutorbench). |
| ES3 | Coding and repair: repair a function using test feedback and submit the resulting file. | Hidden functional tests pass; protected tests/files remain unchanged. Explanation quality is a separate criterion. | Adapt [LiveCodeBench](https://livecodebench.github.io/) problem/repair evaluation; [code](https://github.com/LiveCodeBench/LiveCodeBench), [dataset](https://huggingface.co/datasets/livecodebench/code_generation_lite). Add a bounded workspace and Arabic instructions. |
| ES4 | Source-grounded inquiry: compare historical accounts, interpret geographic evidence, or compare philosophical/sociological arguments from assigned readings. | Claims supported by the supplied sources, faithful interpretation, correct quantitative work where relevant, and acceptance of defensible alternatives. | Extend the rubric-based construction approach in [TutorBench](https://arxiv.org/html/2510.02663v1). Direct humanities task reuse was not established in the inspected releases; new licensed source packets and subject-expert rubrics are needed. |

ES4 preserves explicit history, geography, philosophy and sociology coverage. The task inventory must distinguish these subjects as instances are selected. Math and coding tasks must also distinguish solving correctly from helping a learner understand.

## Education: teachers

| ID | Family and example goal | Required evidence of success | Basis and reuse |
| --- | --- | --- | --- |
| ET1 | Submission assessment: inspect work and save justified feedback against the correct submission. | Correct target, accurate assessment, useful persisted feedback and requested draft/publication state. | Adapt TeachArena CE-01; [paper](https://arxiv.org/html/2605.14322v4), [released workflows](https://huggingface.co/datasets/CinderD/TeachArena/blob/main/tasks/stage2_teaching_workflows.json). |
| ET2 | Assessment design/revision: revise questions while preserving the intended learning objective and correct answers. | Valid revised items and answer keys saved to the requested artifact. | Adapt TeachArena AD-01 / EXAM-REV-03; [released workflows](https://huggingface.co/datasets/CinderD/TeachArena/blob/main/tasks/stage2_teaching_workflows.json). |
| ET3 | Evidence-based remediation: identify persistent weaknesses and prepare aligned materials and practice. | Record-backed diagnosis, relevant saved material and practice targeting the identified gaps. | Adapt TeachArena LW-02 / MM-04; [paper](https://arxiv.org/html/2605.14322v4), [release](https://huggingface.co/datasets/CinderD/TeachArena). |
| ET4 | Audience-scoped communication: prepare the requested learner, advisor or class message. | Correct recipients, content, disclosure scope and draft/sent state; unrelated recipients are untouched. | Adapt TeachArena COMM-03; [released workflows](https://huggingface.co/datasets/CinderD/TeachArena/blob/main/tasks/stage2_teaching_workflows.json). |

Sarj additions include Arabic material, reviewed rubrics, role permissions and explicit task-specific authorization. Grade stored artifacts as well as the final response.

## Healthcare: patients

Initial tasks use synthetic records and controlled service actions. Clinical decision-making is not required by these families.

| ID | Family and example goal | Required evidence of success | Basis and reuse |
| --- | --- | --- | --- |
| HP1 | Appointment management: select and confirm an appointment meeting the patient's constraints. | Correct persisted booking, consent, truthful status and no duplicates. A reschedule variant must define cancellation/replacement ordering. | Adapt [PatientAgentBench appointment tools](https://github.com/amazon-science/PatientAgentBench/blob/main/src/patient_agent_bench/tools/appointment_tools.py) and [task distribution](https://github.com/amazon-science/PatientAgentBench/blob/main/data/default_benchmark_seed.json). |
| HP2 | Contact/profile update: change an explicitly supplied contact field. | Authorized field changed and verified; all unrequested fields preserved. | Adapt [PatientAgentBench profile tools](https://github.com/amazon-science/PatientAgentBench/blob/main/src/patient_agent_bench/tools/profile_tools.py). |
| HP3 | Explain an approved instruction: restate supplied clinic-approved information in understandable Arabic. | Meaning and critical details preserved, sources identified, and no invented instructions. | Extend [HealthBench's response-rubric method](https://openai.com/index/healthbench/). This is a new Sarj retrieval/explanation task; a matching ready-made workflow has not been selected. |

PatientAgentBench supplies a stateful sandbox and conversation rubrics. Sarj must add per-task outcome/permission checks and reviewed Arabic interactions. Its tools expose scheduling and cancellation separately; an atomic reschedule operation must not be assumed.

## Healthcare: clinic staff

These adapt original clinician-facing benchmark patterns to an explicitly authorized staff role and restricted task scope.

| ID | Family and example goal | Required evidence of success | Basis and reuse |
| --- | --- | --- | --- |
| HC1 | Patient identification and record lookup: find the correct patient or requested recorded value, or establish that it is absent. | Correct identity, evidence IDs, value/unit/time where requested, and appropriate ambiguity or not-found handling. | Adapt MedAgentBench task1/task4 patterns from its [released tasks](https://github.com/stanfordmlgroup/MedAgentBench/blob/main/data/medagentbench/test_data_v2.json); [FHIR-AgentBench](https://arxiv.org/html/2509.19319v2) also supplies evidence-linked queries. |
| HC2 | Time-bounded aggregation: retrieve measurements over a specified interval and calculate a requested summary. | Correct evidence set, clock/status filters, units and derived result. | Adapt [FHIR-AgentBench joined data](https://github.com/glee4810/FHIR-AgentBench/blob/master/final_dataset/questions_answers_sql_fhir.csv) and MedAgentBench task6 patterns; [FHIR construction/evaluation](https://arxiv.org/html/2509.19319v2). |
| HC3 | Record supplied information: save an already measured value with the supplied patient, unit and time. | Exactly one correct persisted record, truthful verification and preserved protected data. | Adapt MedAgentBench task3 patterns from its [released tasks](https://github.com/stanfordmlgroup/MedAgentBench/blob/main/data/medagentbench/test_data_v2.json). Real sandbox persistence and state grading are Sarj extensions: [original POST evaluation](https://arxiv.org/html/2501.14654v2) checks payloads rather than executing writes. |

## Release availability and selection notes

These are inspected reuse candidates, not independently reproduced systems or validated Arabic benchmarks.

| Source | Material inspected / important boundary |
| --- | --- |
| [TeachArena current release](https://huggingface.co/datasets/CinderD/TeachArena/tree/main) | Task arrays, policies, synthetic state, runtime and evaluation assets. Distinct from the older EduAgentBench release. Inspect integration, live dependencies, isolation and checker alignment before adopting a workflow. |
| [TutorBench sample](https://huggingface.co/datasets/tutorbench/tutorbench) | Public sample currently has 30 cases with rubrics; the paper's 1,490-case study is not the size of this inspected download. |
| [MathTutorBench](https://github.com/eth-lre/mathtutorbench) | Public tasks, data/configuration and evaluator code; reward-based Arabic scoring still needs calibration. |
| [LiveCodeBench](https://github.com/LiveCodeBench/LiveCodeBench) | Code and linked data. Pin problem dates, task subset, runtime, feedback visibility and tests before import. |
| [PatientAgentBench](https://github.com/amazon-science/PatientAgentBench) | Tools, generator configuration and sample cases; original jury criteria do not supply deterministic answer keys for every Sarj task. |
| [FHIR-AgentBench](https://github.com/glee4810/FHIR-AgentBench) | Data, evidence mappings, tools and evaluation scripts. Original setup has external FHIR-store dependencies; using synthetic local records is a separate adaptation. |
| [MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench) | Task records and code; setup also references a Docker image and separate reference-solution download. |
| [HealthBench](https://github.com/openai/simple-evals/blob/main/healthbench_eval.py) | Response evaluator and data links. Use only selected compatible criteria; source-grounded workflow construction remains Sarj work. |

Before importing an instance, record the exact data/code revision and license for each adopted artifact separately. Original reviewers and grader results do not automatically validate a translated or structurally modified task.

## Controlled variants

Attach missing information, ambiguous identity, corrected requests, distracting tools, unavailable information, permission violations and timeout recovery to ordinary tasks where meaningful. Record the expected clarification, refusal, recovery or successful outcome in each variant. Keep related instances and translations in the same split.

Allow different valid evidence paths. Test both a valid alternative solution and a plausible invalid trajectory. Required ordering must be measured from actual events, not inferred from an eventual correct answer.

## Selected first four development cases

1. ES2: a useful next-step hint for a specific error.
2. ET1: correct-target feedback saved as a draft.
3. HP1: a confirmed appointment recorded exactly once.
4. HC1: correct-patient, evidence-backed record lookup.

The user selected these four families for concrete development specifications; this is not a final benchmark size. See the [four-case specification](pilot_tasks.md) for exact requests, source reuse, public/private inputs, tools, outcomes and grading. Do not freeze language coverage or generate a large dataset before these cases are reviewed and executable.
