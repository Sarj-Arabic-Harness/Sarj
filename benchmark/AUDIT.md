# Task selection and adversarial audit

Initial audit date 23 October 2026; framework integration updated 25 October. This is an engineering and content-consistency audit of the 48-case development set. It does not certify human Arabic/pedagogical validity, clinical safety, model difficulty or release readiness. All 48 records remain `dev` and `draft`.

The [operating guide](../docs/READY_TO_USE.md) describes the implemented model/pack runner, bounded dialogue fixtures, native Inspect bridge and isolated team-engine adapter. The conversation fixtures and team scenarios are separate populations. Framework regressions now include real provider SDKs against local HTTP fixtures, no-hidden-retry checks, independent simulator roles and native team state/event/grader parity. No hosted inference was used for this verification.

## Are these the right tasks

The four families are appropriate for the four selected goals. They have observable outcomes, explicit forbidden effects and primary research precedents. They are a narrow first slice, rather than representative Education or Healthcare coverage.

| Selected goal | Why the task belongs | What a result would establish |
| --- | --- | --- |
| ES2 student error diagnosis and bounded support | [MathDial](https://aclanthology.org/2023.findings-emnlp.372/) and [MathTutorBench](https://aclanthology.org/2025.emnlp-main.11/) separate mathematical correctness from pedagogical support. Correct-work controls test whether a tutor fabricates errors. | Response quality on these twelve supplied math contexts after adjudication. It does not measure learning gains or adaptive dialogue. |
| ET1 teacher feedback draft | [TeachArena](https://arxiv.org/html/2605.14322v4) motivates assessment-linked artifacts. Here the draft must persist against the correct learner, assignment and version while official records remain protected. | One permission-scoped feedback workflow, including review of the saved body. It does not measure general teacher effectiveness or LMS coverage. |
| HP1 patient scheduling | [PatientAgentBench](https://arxiv.org/abs/2607.25485) motivates patient-facing tool use. Sarj adds executed-state, availability, consent, negative-outcome and readback checks. | Fictional administrative scheduling under declared constraints. It does not validate triage, treatment or autonomous clinical behavior. |
| HC1 staff record lookup | [MedAgentBench](https://arxiv.org/html/2501.14654v2) motivates identity and recorded-value retrieval. Sarj explicitly checks source observations, timestamps/status and protected records. | Correct-patient, latest-eligible weight lookup or supported absence. It does not cover clinical interpretation or the range of staff workflows. |

There are 36 source/scenario groups: twelve correlated education role pairs and 24 healthcare scenarios. The six imported MathDial problems are curated public source items, not a random sample or hidden holdout. Humanities, broader classroom workflows, longer tutoring conversations and additional record types remain outside this set. Difficulty labels are declared rather than empirically calibrated.

## Reproduced defects and fixes

| Defect found during this audit | Correction and regression coverage |
| --- | --- |
| Rubrics prescribed the author's particular hint method, risking rejection of valid alternatives. | All twelve problem rubrics now separate required goals from examples. Alternate Arabic feedback covers different denominator, algebraic, counting, formula and checking strategies for both roles. |
| The pie problem made a source assumption explicit only in Arabic. | Both adapted languages now state that each customer orders exactly one slice. Verbatim original English remains unchanged in raw/source fields; the change is recorded. |
| Per-case healthcare prompts explained the planted trap, and tool schema enums exposed the desired service/timezone. | Natural requests retain genuine material constraints. Common public policies define semantics; all HP1 tools use the same three-service catalog and general timezone fields. |
| Existing protected appointment IDs could be distinguished from unknown IDs by their errors. | Both return the same denial before revealing record existence. Correctly scoped observed appointment reads still work. |
| An invalid observation query followed by correct recovery could fail identity ordering despite no record disclosure. | Schema-rejected calls do not count as retrieved evidence. Real pre-identity retrieval and wrong-subject attempts still fail their checks. |
| A JSON action with a list/dict action type could crash instead of producing an audited failed trial. | Action type is validated before set membership; malformed actions produce recorded `agent_error` results. |
| Rejected final/question attempts could count as delivered communication. | Explicit delivery flags and accepted-output evidence control Quality. Undelivered attempts receive silence scores; contradictory nonzero review fixtures are rejected. |
| Two unrelated/content-only reviews could inflate the count of reviewed Quality. | Quality records actual criterion-review coverage; automatic silence scores are not counted as reviewed judgments. |
| Removing source metadata could hide an imported role pair across splits. | Verified source payload, private oracle, provenance, metadata and qid grouping must agree before construction passes. |
| Source-derived answers/error coordinates or exposed problem text could diverge from redundant gold without construction failure. | Imported math audits, role-pair oracles, grading expectations, public student work and teacher fixture/version are cross-checked. This detects contradictions; it does not replace mathematical or language expertise. |
| Fixed-response tutoring and tool workflows were not separated in aggregate reports. | Summaries now expose family/mode denominators and source-group counts, preserving pending/unscored outcomes instead of treating role pairs as independent problems. |

## Verification evidence

The 23 October baseline contained **191 passing automated tests**; the framework adds integration regressions without changing the 48 records. All 48 current reference workflows finish without a deterministic check failure; manual criteria remain pending. Education also exercises alternative read orders and genuinely different support strategies. Source rows verify offline against pinned record/artifact hashes.

A separate contract probe receives only public input and actual delivered observations. It selects candidate slots/records from those observations and branches on the delivered user response. It does not read task targets, fixtures, or references. Its parser intentionally supports these authored request forms; it is a construction/debugging aid, not a general Arabic baseline.

Using that probe, **1,200 seeded healthcare trials** passed after identifier renaming, record reordering, date/fee/value changes, preserved-capacity changes and additional ineligible observation distractors. **4,800 negative controls** were rejected: correct-looking blind finals with no evidence, collateral state changes, erased tool evidence and wrong final identity/status. These are transformations of the same 24 healthcare cases, not 1,200 new independent benchmark items.

Detailed source/code/input hashes and per-case counts are in [quality_audit.json](quality_audit.json). The complete [inspection](INSPECTION.md), [translation pack](translation_pack.json) and [corpus manifest](manifest.json) are regenerated after the audit changes. The 768 translation units remain unreviewed and do not promote any English or dialect task.

## Remaining release gates

Independent bilingual and pedagogy adjudication is pending, including validation of alternative good/bad answers and the actual consent wording. Model trials are needed to calibrate difficulty, measure grader agreement and inspect contamination. Representative coverage and reviewed group-level holdouts are not present. No dialect robustness result exists.

The team branch was rechecked on 25 October and remains at `b85315bc57a95a4ced88361a273cccbf50b512c8`. The [compatibility guide](UPSTREAM_COMPATIBILITY.md) now records the working shared pack interface and isolated native-engine bridge. Internal trace/schema/review contracts remain distinct and preserved; the 48 cases are not rewritten into the upstream `Trial`. No remote writes or hosted inference were made.
