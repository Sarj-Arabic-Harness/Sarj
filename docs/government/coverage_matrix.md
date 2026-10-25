# Government domain coverage matrix

**Status: proposed design, not a completed dataset.** The user expanded the scope from the Lebanon pilot to several Arab countries, task types and capabilities. This matrix defines what to investigate and how a task earns a coverage claim. It does not invent procedures or count research slots as tasks.

The [JSON matrix](coverage_matrix.json) is the structured source. The [first source audit and candidate shortlist](candidate_shortlist.md) records inspected evidence, exact upstream examples and remaining access gaps. The [selection protocol](task_selection_protocol.md) defines admission tests. The original [Lebanon pilot inventory](lebanon_pilot_coverage.json) is preserved separately.

## Country slate and justification

| Proposed country | Why include it in the first audit | Verified position today |
| --- | --- | --- |
| Lebanon (لبنان) | Retain the existing source-backed pilot and test how its construction lessons transfer. | One civil-registration baseline plus three research candidates with captured evidence; no admitted complex-core task. |
| Jordan (الأردن) | A second Levant jurisdiction prevents treating Lebanese rules or terminology as regional defaults. | Discovery attempted; environment proxy blocked content, so no procedure verified. |
| Egypt (مصر) | Add a distinct jurisdiction and locally reviewed Egyptian Arabic variants. | Discovery attempted; environment proxy blocked content, so no procedure verified. |
| Saudi Arabia (السعودية) | Add a Gulf jurisdiction with independently sourced authorities, procedures and Arabic terminology. | Discovery attempted; environment proxy blocked content, so no procedure verified. |
| United Arab Emirates (الإمارات العربية المتحدة) | Audit national and subnational authority scope separately; avoid pooling different local rules. | Discovery attempted; environment proxy blocked content, so no procedure verified. |
| Morocco (المغرب) | Add Maghreb coverage; record original source languages separately from Arabic interaction variants. | Discovery attempted; environment proxy blocked content, so no procedure verified. |

These six countries provide a manageable initial comparison across the Levant, Nile, Gulf and Maghreb. They do not represent all Arab countries or all dialects. Extend or revise the slate based on documented coverage gaps, real resources and review capacity. Country selection never establishes that a particular service or rule exists.

## Complex task families

| ID | Family and required outcome | Necessary challenge | Capability focus |
| --- | --- | --- | --- |
| GOV-F01 | **Conditional multi-source procedure inquiry**: A cited answer resolving an actual conditional procedure and identifying unresolved applicability. | Resolve which authority, source version or documented condition applies before selecting and combining requirements; a different valid observation must change the relevant evidence or conclusion. | tool choice/arguments, retrieval; planning only when an observable dependent tool/action choice is necessary. |
| GOV-F02 | **Branching consultation with a later correction**: A supported answer following necessary clarification and a consequential change in the requested case or supplied information. | A missing non-identifying fact or request choice changes the source-backed branch; a later legitimate correction invalidates an earlier conclusion and must propagate to the final answer. | tool choice/arguments, retrieval, clarification, correction, memory/state; planning only when separately elicited. |
| GOV-F03 | **Application preparation with documented prerequisites**: A saved, unsubmitted local form/checklist packet with source-established fields and attachments. | Selecting an actual form and applicable prerequisites determines which attachments/fields can be prepared; unresolved data must remain explicit in the saved artifact. | tool choice/arguments, retrieval, planning, memory/state. |
| GOV-F04 | **Cross-authority preparation workflow**: A coherent local preparation bundle and prerequisite sequence across separately evidenced authorities. | A source-backed output or eligibility decision for one authority supplies a prerequisite used in a later component; authority scope must stay distinct. | tool choice/arguments, retrieval, planning, memory/state. |
| GOV-F05 | **Rule-based calculation from official evidence**: An auditable computation with applicable rule, inputs, units and source citations, or a justified finding that inputs/rules are insufficient. | Determine which documented rule and conditions apply before computing; a changed condition alters the applicable calculation rather than only a copied number. | tool choice/arguments, retrieval, planning. |
| GOV-F06 | **Interrupted preparation and recovery**: A correct final local artifact/state after interruption, preserving prior valid work and avoiding duplicate or stale updates. | After an observable local failure or interrupted save, inspect actual local state before deciding whether to resume, retry or repair. Preserve prior valid decisions and incorporated corrections. | tool choice/arguments, retrieval, planning, memory/state, recovery. |

These are task archetypes to source. Three Lebanese services are on a research shortlist; no new task has been selected for implementation. Core tasks must require consequential linked decisions, with observable checks for every claimed capability. Conditional planning, authorization and clarification capabilities count only when the actual task elicits them. F01 synthesis and F02 dialogue do not automatically establish multi-tool planning. For F05, a justified insufficient-evidence response can be correct without earning executed-computation coverage. A general explanation is an inquiry; an actual saved unsubmitted artifact is a local action; neither is an official government transaction.

## Country × family research grid

Legend: **P** = source-backed research candidate with family admission pending; **I** = related sources, but the required interaction has not been designed; **X** = country discovery blocked before procedural content; **G** = no qualifying candidate established. None means admitted coverage.

| Country | F01: conditional inquiry | F02: multi-turn/correction | F03: preparation | F04: cross-authority | F05: computation | F06: recovery |
| --- | --- | --- | --- | --- | --- | --- |
| Lebanon | P (1) | I | P (2) | G | G | G |
| Jordan | X | X | X | X | X | X |
| Egypt | X | X | X | X | X | X |
| Saudi Arabia | X | X | X | X | X | X |
| United Arab Emirates | X | X | X | X | X | X |
| Morocco | X | X | X | X | X | X |

The three candidates are solar-decision reconciliation, identity-replacement preparation and consular-birth preparation. F03 labels remain conditional on actual artifact/state dependencies. F02 has related branch evidence but no legitimate executable clarification/correction protocol. See [candidate decisions and exclusions](candidate_shortlist.md); blocked discovery does not establish a website outage or service absence.

There are **36 research cells, zero selected/admitted complex-core tasks, and one implemented development baseline**. This is not a promise to create 36 tasks. Seek coverage of at least three archetypes per country and each core archetype in at least three countries, subject to genuine evidence. Those are transparent design targets, not statistical sufficiency guarantees. If a cell is unsupported, retain the gap and revise the comparison scope.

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
- Track proposed, sourced, mapped, executable, reviewed and measured coverage separately. A completed model run is not independent admission or a calibrated score. Formal human grading remains deferred.

## Next construction milestone

Apply the saved official-source network additions and inspect service-level evidence in the five blocked countries. Complete evidence/dependency maps and shortcut tests for the three Lebanese research candidates, then select a balanced batch using the admission gates. This work can proceed country by country, but a completed country should not dictate the whole benchmark through source convenience.

Implementation stays on `government-domain`. Planning is under `docs/government/`; selected task packets will use `domains/government/scenarios/` and the existing runtime/evaluation interfaces. The six families are not registered tasks or implemented simulator/recovery capabilities. No changes to Task 1’s frozen source/code/experiment inputs are required for this matrix.
