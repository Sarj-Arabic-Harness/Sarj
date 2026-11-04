# Current cohort comparison

The previous static-cohort comparison is [archived](archive/2026-11-04/COHORT_COMPARISON.before_interaction.md). The active registry now selects interactive Arabic adaptations; original source samples and Karnib’s implementation remain preserved.

| Aspect | Ali’s active cohort | Karnib’s Islamic/commercial cohort |
| --- | --- | --- |
| Population | 330 Arabic agent workflows; 200 conversations preserved separately | 200 authored tasks: 100/domain; 10 runtime-integrated at the pinned revision |
| Interaction | ES2/ET6: source evidence elicitation; HC1/HC2: patient/window clarification and verified reads; HC3: details, identity, scoped approval and one write; ETW: 25 LMS tools and saved artifacts; selected workflows add correction/recovery | Broader service inquiries/transactions, with hybrid users, clarification, corrections, consent and recovery |
| Source relationship | Existing MathDial/TeachArena/MedAgentBench material and record adaptations; new interaction wrappers are Sarj-authored and labelled | Authored scenarios grounded mostly in external service documents/API rules; references do not establish real user episodes |
| Simulation | Hybrid meaning classifier sees public dialogue; controller returns only source-bound facts and owns scope | Existing native hybrid interpreter/controller and task-specific rules |
| Grading | All original outcome/semantic checks retained, plus actual fact delivery, pre-write confirmation and pending dialogue review | Native outcome/state/process/safety checks with separate semantic/Quality review |
| Execution | Same shared runner/lifecycle; LocalTrial/FHIR and released LMS tools; controlled session events | Same shared outer lifecycle through the preserved native bridge |

Ali’s active agent cohort covers four families. ES2/ET6 remain conversation diagnostics. All eight requested capability categories are represented, with the [documented scope limits](CAPABILITY_WORKFLOWS.md): within-trial memory, short clinical planning, and explicitly uncommitted recovery. Adaptive learning, patient-facing appointment coverage and human-validated simulator behavior remain unestablished. Human review stays pending. See [the current inspection](../runs/capability-implementation-20261104/inspection/INDEX.html) and [Karnib’s pinned inventory](../integrations/native_engine/source/docs/reports/dataset_200_2026-11-01/README.md).
