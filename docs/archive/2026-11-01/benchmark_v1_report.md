# Education and healthcare benchmark build

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

The local branch now contains **48 runnable development cases across 36 underlying scenarios**, extending the four engineering pilots. All new records use the team's `0.5-draft` envelope and have stable source/problem grouping, exact requests, per-case initial records, offered tools, private outcomes and grading criteria.

| Role | Cases | Distinguishing coverage |
| --- | ---: | --- |
| Student ES2 | 12 | Twelve mathematical topics/contexts, first-error positions 1–4, two correct-work controls, bounded assistance. |
| Teacher ET1 | 12 | The same twelve problems in a persisted-feedback workflow; target linkage, versions, peer privacy, idempotency and protected grades/publication. |
| Patient HP1 | 12 | Eight bookings, two unavailable appointments, two explicit declines; fees, services, capacity, local dates/timezones, consent and readback. |
| Clinic staff HC1 | 12 | Ten supported values and two absence outcomes; duplicate names, DOB, status, future measurements, late uploads and protected patients. |

Twelve role instances adapt **six imported MathDial questions and simulated-student attempts**. Thirty-six instances use original synthetic content. Eight unchanged upstream rows are retained, including two unused reserves, with pinned revision/row IDs, exact-byte hashes, attribution and license evidence. Source-derived content retains the pinned GitHub CC BY-SA 4.0 terms; the differing official Hugging Face declaration is documented. Other cited papers supply methods, with no upstream patient records or graders imported.

All active requests and required prose are Arabic MSA. English counterpart requests are drafts. Public policies/tools/errors and healthcare context remain English; education task prose is Arabic and healthcare identity/record labels are mixed. The current translation handoff contains **768 text units**, including the teacher fixture text actually exposed through permitted tools, with source hashes and editable review fields.

Verification completed on 22 October 2026:

- **170 automated regression tests passed**, including dataset integrity, mathematical source audits, alternative legitimate traces, prohibited actions, version conflicts, consent/decline, absence evidence, private-data projection and tampering.
- All **48 authored reference workflows** completed with no deterministic check failures. Required human criteria remain pending; this is fixture/checker verification, not model accuracy.
- Construction checks, the formal benchmark profile, all retained source hashes, translation-pack structure and cross-source split grouping passed.
- Independent agent review found and removed public assignment-title diagnoses and target-marked healthcare IDs. Difficulty labels remain declared rather than empirically measured.

All 48 records are `dev`. There is no held-out release, completed independent human bilingual/pedagogical review, real-model experiment or dialect robustness result. The inspected latest team commit is `b85315bc57a95a4ced88361a273cccbf50b512c8`. It shares the authoring envelope, but its commercial/Islamic engine has different registry, action, handler, schema and trace interfaces; these cases currently execute through the local education/healthcare runner. The [compatibility assessment](../../../benchmark/UPSTREAM_COMPATIBILITY.md) specifies the required integration work.

Start with the [datasheet and six concrete examples](../../../benchmark/DATASHEET.md), [complete 48-card inspection](../../../benchmark/INSPECTION.md), [schema](../../../benchmark/SCHEMA.md), [search index](../../../benchmark/catalog.jsonl) and [editable translation pack](../../../benchmark/translation_pack.json). Commands are in the [benchmark guide](../../../benchmark/README.md). All changes and run artifacts remain local; no provider calls, pushes or remote writes were made.

## Adversarial audit on 23 October

The [audit report](../../../benchmark/AUDIT.md) records reproduced defects and their corrections: reference-method overfitting in rubrics, a cross-language assumption mismatch, answer cues in prompts/contracts, an appointment existence leak, recovery false-fails, malformed-action handling, undelivered-response credit, false review counts and duplicated source/gold inconsistencies. Summaries now separate fixed-response and workflow modes and report correlated source groups.

The updated suite passes **191 automated tests**. Public-observation-only probes complete all 24 healthcare cases and **1,200 seeded equivalent-world trials**; all **4,800 negative controls** are rejected. These are software sensitivity and construction checks, not independent benchmark items or model-performance measurements. Human review and the stated release/integration boundaries remain pending.
