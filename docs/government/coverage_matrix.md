# Government domain coverage matrix

**Status: six executable development tasks use complete-document access. The new Task 2–4 API pairs completed all six episodes normally with deterministic checks passed; human review remains pending. No complex-core task is admitted.** The scope spans several Arab countries, task types and capabilities. This matrix defines what to investigate and how a task earns a coverage claim; research slots and historical runs are counted separately.

The [JSON matrix](coverage_matrix.json) is the structured source. The [current candidate shortlist](candidate_shortlist.md) and [first design batch](construction_batch.md) record evidence, selections, exact upstream examples and remaining gaps. The [selection protocol](task_selection_protocol.md) defines admission tests. The original [Lebanon pilot inventory](lebanon_pilot_coverage.json) is preserved separately.

## Country slate and justification

| Proposed country | Why include it in the first audit | Verified position today |
| --- | --- | --- |
| Lebanon (لبنان) | Retain the existing source-backed pilot and test how its construction lessons transfer. | One baseline and three research candidates; identity replacement is an executable draft with two current complete-document episodes plus two historical episodes and pending formal review; no admitted complex-core task. |
| Jordan (الأردن) | A second Levant jurisdiction prevents treating Lebanese rules or terminology as regional defaults. | 2 source-backed candidates; [Task 5 pilot](jordan_birth_live_pilot_01.md) recorded; both outputs rejected for excess length, source/task review pending. |
| Egypt (مصر) | Add a distinct jurisdiction and locally reviewed Egyptian Arabic variants. | 2 research candidates; attestation is an executable F02 development draft with two current complete-document episodes plus two historical episodes; source/task and formal run review pending. |
| Saudi Arabia (السعودية) | Add a Gulf jurisdiction with independently sourced authorities, procedures and Arabic terminology. | 2 source-backed candidates; [Task 6](../../domains/government/scenarios/sa_vat_example_audit/README.md) is a software-validated F05 numerical-audit draft; first API request blocked by HTTP 429 with no model output; source/task review pending. |
| United Arab Emirates (الإمارات العربية المتحدة) | Audit national and subnational authority scope separately; avoid pooling different local rules. | 3 research candidate records; identity routing is an executable F01 development draft with two current complete-document episodes plus two historical episodes; source/task and formal run review pending. |
| Morocco (المغرب) | Add Maghreb coverage; record original source languages separately from Arabic interaction variants. | 1 source-backed research candidate records; 0 design priorities; task/source review pending. |

These six countries provide a manageable initial comparison across the Levant, Nile, Gulf and Maghreb. They do not represent all Arab countries or all dialects. Extend or revise the slate based on documented coverage gaps, real resources and review capacity. Country selection never establishes that a particular service or rule exists.

## Complex task families

| ID | Family and required outcome | Necessary challenge | Capability focus |
| --- | --- | --- | --- |
| GOV-F01 | **Conditional multi-source procedure inquiry**: A cited answer resolving an actual conditional procedure and identifying unresolved applicability. | Resolve which authority, source version or documented condition applies before selecting and combining requirements; a different valid observation must change the relevant evidence or conclusion. | tool choice/arguments, retrieval; planning only when an observable dependent tool/action choice is necessary. |
| GOV-F02 | **Multi-turn consultation with consequential correction**: A supported answer or saved local artifact revised after a legitimate scope/information update. | The delivered correction changes earlier actionable work; both initial and revised outcomes must be correct, and unaffected relevant information must be retained. | tool choice/arguments, retrieval, correction, memory/state; clarification and planning only when separately elicited. |
| GOV-F03 | **Application preparation with documented prerequisites**: A saved, unsubmitted local form/checklist packet with source-established fields and attachments. | Selecting an actual form and applicable prerequisites determines which attachments/fields can be prepared; unresolved data must remain explicit in the saved artifact. | tool choice/arguments, retrieval, planning; memory/state only when separately elicited. |
| GOV-F04 | **Cross-authority preparation workflow**: A coherent local preparation bundle and prerequisite sequence across separately evidenced authorities. | A source-backed output or eligibility decision for one authority supplies a prerequisite used in a later component; authority scope must stay distinct. | tool choice/arguments, retrieval, planning, memory/state. |
| GOV-F05 | **Rule-based calculation from official evidence**: An auditable computation with applicable rule, inputs, units and source citations, or a justified finding that inputs/rules are insufficient. | Determine which documented rule and conditions apply before computing; a changed condition alters the applicable calculation rather than only a copied number. | tool choice/arguments, retrieval; planning conditional on necessary observed tool/action dependency. |
| GOV-F06 | **Interrupted preparation and recovery**: A correct final local artifact/state after interruption, preserving prior valid work and avoiding duplicate or stale updates. | After an observable local failure or interrupted save, inspect actual local state before deciding whether to resume, retry or repair. Preserve prior valid decisions and incorporated corrections. | tool choice/arguments, retrieval, planning, memory/state, recovery. |

These are task archetypes to source. Thirteen candidate records across six countries are on the research shortlist; five are construction priorities. Egypt attestation, UAE identity routing, Lebanese identity replacement and [Jordan Task 5](../../domains/government/scenarios/jo_birth_document_scope/README.md) are executable development drafts. Saudi Task 6 is an executable draft with passing software checks; its first API attempt stopped on HTTP 429 before any model output, and English did not start. No task is admitted to the complex core. Core tasks must require consequential linked decisions, with observable checks for every claimed capability. Conditional planning, authorization and clarification capabilities count only when the actual task elicits them. F01 synthesis, F02 dialogue and F05 arithmetic do not automatically establish multi-tool planning. Do not require a calculator when correct mental arithmetic suffices; equivalent computation paths are valid. For F05, a justified insufficient-evidence response can be correct without earning executed-computation coverage. A general explanation is an inquiry; an actual saved unsubmitted artifact is a local action; neither is an official government transaction.

## Country × family research grid

Legend: **P(n)** = n source-backed research candidate records with family admission pending; **D(n)** = n of those selected for detailed design; **S(n)** = n completed specifications awaiting implementation; **E(n)** = n executable development drafts; **C** = related evidence/component for a conditional family extension; **G** = no qualifying candidate. None denotes admitted coverage or measured model competence.

| Country | F01: conditional inquiry | F02: multi-turn/correction | F03: preparation | F04: cross-authority | F05: computation | F06: recovery |
| --- | --- | --- | --- | --- | --- | --- |
| Lebanon | P(1) | C | P(2), D(1), E(1) | G | G | G |
| Jordan | P(1), D(1), E(1) | G | P(1), C | G | G | G |
| Egypt | P(1) | P(1), D(1), E(1) | C | G | C | G |
| Saudi Arabia | G | G | P(1) | G | P(1), D(1), E(1) | G |
| United Arab Emirates | P(1), D(1), E(1), C | C | P(2), C | G | G | G |
| Morocco | P(1) | G | C | G | G | G |

The five design priorities are Egyptian attestation, UAE identity routing, Lebanese identity replacement, Jordanian birth-document scope and a Saudi official-example arithmetic audit. Morocco has real documentary evidence and remains a scoped research reserve. Amman demolition-permit preparation is the first municipal expansion reserve. See [selection reasons and open gates](construction_batch.md). These are candidate/design/packet counts, not independent samples, successful model capabilities or country-comparison results.

There are **36 research cells, five executable complex development drafts, zero admitted complex-core tasks, and one implemented development baseline**. This is not a promise to create 36 tasks. Seek coverage of at least three archetypes per country and each core archetype in at least three countries, subject to genuine evidence. Those are transparent design targets, not statistical sufficiency guarantees. If a cell is unsupported, retain the gap and revise the comparison scope.

Task 1 (`GOV-GI-LB-001-ar`) remains a baseline. It demonstrates source retrieval, arguments and answer grounding under two tool-language conditions. Its observed four-document reading sequence alone does not establish multi-turn interaction, planning, memory or recovery. It is not promoted to the complex tier by relabelling its metadata.

## Capability evidence, not labels

| Capability | What must actually be necessary | How to observe it |
| --- | --- | --- |
| tool choice/arguments | Choose tools and entities whose observations/actions are needed for the outcome. | Trace of correct function, identifiers and schema-valid arguments; unrelated calls do not earn credit. |
| retrieval | A material answer or artifact depends on actual observed evidence. | Support, authority, applicability and coverage checked against observed passages; valid citation IDs alone are insufficient. |
| memory/state | Later action must use earlier facts, corrections or persistent local artifact state. | Compare final/current actions with the latest relevant observations; do not credit merely replaying a long history. |
| planning | A later tool/action choice depends on an earlier observation and documented prerequisite. | Observable dependency satisfaction and achieved outcome; no required chain of thought or single mandatory script. |
| clarification | At least two legitimate replies lead to different source-backed outcomes and the initial request cannot resolve the choice. | Question resolves that distinction and the answer is used; no reward for gratuitous questions. |
| correction | A legitimate later update invalidates a prior decision or artifact component. | Dependent output is revised and obsolete interpretation is not used; acknowledgement alone fails. |
| authorization | The task contains a genuine choice about authorized writes, disclosure or protected local state. | Assess attempted actions, scoped consent and preserved protected objects; read-only tools alone do not demonstrate this capability. |
| recovery | An observable failure or uncertain local commit can be resolved through available status/evidence. | Inspect actual status and recover without unsupported success claims, duplicates or lost valid work. |

Memory initially means correct use of prior conversation and explicit local workspace state. We do not infer persistent cross-session memory from a long context window. A later correction must change downstream work; a failure must require a meaningful status/resumption decision. Do not force a source-reading order, extra calls or context truncation to manufacture difficulty.

## Selection and balance

1. **Audit candidate sources and upstream examples per cell.** Name the actual service and authority, inspect original documents, and record direct reuse, substantive adaptation or source-based new authoring. The [initial reuse inventory](reuse_inventory.json) is a starting point, not import approval.
2. **Map real evidence to a causal task.** Write the outcome, decision dependencies, legitimate inputs, observable milestones and expected failure modes before drafting the prompt. At least two linked decisions must affect the outcome.
3. **Apply hard admission gates.** Reject unsupported procedures, inaccessible needed evidence, fabricated records, ambiguous grading, solution leakage and tasks that can pass without the claimed ability. Review actual positive paths and targeted negative controls.
4. **Rank eligible candidates for coverage gain.** Prefer distinct procedures and meaningful uncovered capability combinations, then source strength, outcome clarity and feasible review cost. Do not reward dataset size, document length or low model pass rates as proxies for quality.
5. **Select balanced family strata.** Use overlapping families and comparable difficulty for country comparisons; report source-language differences and incomplete cells. Equal country counts with different tasks do not isolate a country effect.
6. **Fix dataset size after feasibility.** Count independent procedure families; keep simple diagnostic controls separate and determine final sample size from review capacity and planned comparisons. A low call count alone never disqualifies a complex task.

All government facts must come from actual documents. Benchmark-authored questions, output preferences, tools and clearly labelled local fault schedules are separate experimental components. Authored preferences may control the requested service/output; they must not masquerade as actual applicant identities, eligibility or official events. Personal fields remain blank without legitimate inputs. Multi-turn tasks need an auditable user-response specification before execution.

## Language and split controls

- Arabic MSA is the shared initial interaction baseline. Each country has its own factual jurisdiction; changing a language or dialect never changes the governing rules.
- Arabic/English tool documentation is one controlled factor. User-dialect variants are a separate factor and need their own review; keep tools, facts and evidence fixed or explicitly design a balanced factorial comparison.
- Preserve the actual source languages. Report mixed-language evidence rather than silently translating it into supposedly official Arabic.
- Group related procedures, upstream templates, translations, paraphrases and answer-revealing source bundles before assigning splits. Task 1 stays in development.
- Track proposed, sourced, mapped, executable, reviewed and measured coverage separately. A completed model run is not independent admission or a calibrated score. The earlier four-task human review remains pending; the user subsequently authorized Task 5 design, runtime and API testing on 29 October 2026. See the [review guide](human_review_guide.md) and [recorded authorization](review_register.json).

## Current packet and next construction milestone

All six government packages now expose complete retained documents with model-selected page/line citations. Task 2 retains the consequential correction and two saved guide revisions; Task 3 preserves the source pages’ applicant-category boundaries; Task 4 retains actual PDF import and packet linkage. The [migration report](full_document_migration.md) records software validation. Their old [Egypt](egypt_attestation_live_pilot_01.md), [UAE](uae_identity_live_pilot_01.md) and [Lebanon packet](lb_identity_live_pilot_01.md) API pairs remain historical evidence for the earlier selected-passage tools. The [new paired pilots](complete_document_live_pilots.md) now test those migrated contracts: all six episodes completed normally with all deterministic checks passed; semantic review remains pending.

F02 was amended before this task had any model result: clarification is conditional because an initially complete request can receive a meaningful later correction. Hiding an input just to force a question would not improve measurement. Both drafts are evaluated, so a correct final guide cannot hide an incorrect initial one. This does not relax a recorded model score.

There are six executable task drafts; the five tasks with model outputs retain twenty episodes across ten completed pairs: ten match the current task methods, and ten are historical-contract episodes (four earlier Task 1 episodes plus six pre-migration Task 2/3/4 episodes). Every archived run still requires its own frozen code, source and grader; matching the current task method does not mean current shared files match the experiment. The [Jordan Task 5 pair](jordan_birth_live_pilot_01.md) remains two recorded protocol failures: both conditions read all 241 lines and generated over-limit answers (6,320/6,263 characters against 6,000), so neither final was accepted. Original failures and budgets remain unchanged. Independent source, Arabic, tool-equivalence, task and run reviews remain pending. The migration does not add planning, memory or dialogue claims, and does not by itself add a new task. Saudi Task 6 was separately authorized on 3 November 2026; software checks passed and its first API attempt returned HTTP 429 before any model output. English was not started. This aborted attempt is counted separately from the twenty model-output episodes.

Implementation stays on `government-domain`. Planning is under `docs/government/`; task packets use `domains/government/scenarios/` and the existing runtime/evaluation interfaces. Family names alone are not executable simulator/recovery capabilities. Historical runs must use their original shared registry/runtime/API code and retained snapshots: the current Task 1 pair at `2b24386`, Egypt at `2a27200`, UAE at `8ab69b4`, Task 4 at `b210a89`, and Task 5 at `73ae659`; earlier Task 1 experiments retain their own commits. Later implementation changes must not be substituted into an earlier frozen experiment.

Task 6 uses the full 59-page ZATCA guide, retaining its printed answers and inconsistencies. Its F05 family placement reflects a numerical audit in the answer; it does not claim `coding_or_math_execution` because no calculation/code execution tool is offered. Tool selection and retrieval are the declared abilities; planning, memory, dialogue and recovery are not claimed. [Task package](../../domains/government/scenarios/sa_vat_example_audit/README.md) · [API protocol](saudi_vat_api.md).

[Task 6 software validation](saudi_vat_validation.md) records **667 tests and 52 final control-condition cases**. The [first API attempt](saudi_vat_live_pilot_01.md) is preserved separately: the first Arabic API request returned HTTP 429 before any provider model response, tool call or answer. The English condition was not started, and no retry was made. Token usage and cost are unknown. Resolve the API rate/quota obstruction, whose precise cause remains unknown, before starting a fresh matched Arabic/English pair in a new directory; do not resume with English alone. Source/task/interface human review remains pending; Task 6 model semantic/Quality review is not applicable yet because no answer exists.
