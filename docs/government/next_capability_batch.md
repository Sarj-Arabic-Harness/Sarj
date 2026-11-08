# Capability requirements before the next government batch

Implementation status (2026-11-08): [Batch08](batch08.md) registers all ten packages71–80 and [Batch09](batch09.md) adds Tasks81–90. The [current audit](coverage_matrix.md) covers89 packages, including six applicant-PDF tasks, two native browser-form draft tasks, six finite-clarification tasks and three fresh-session handoffs. The user explicitly permitted labelled fictional case data while keeping official materials authentic. Those descriptions are not genuine applicant dossiers. The original prospective requirements below remain the historical selection baseline. Human admission is pending; local draft completion does not establish government acceptance or legal correctness.

Before this batch, the user requested a rerun of failed Tasks 61–70 conditions and a diversity review. At that point, the 69 packages were concentrated in retained-document reasoning and local preparation artifacts. This plan reserved new outcomes without claiming that their sources, case inputs or runtime capabilities already existed. Baseline counts below describe that pre-batch assessment; use the current audit for updated counts.

## What changes in selection

Reserve the next ten slots for the gaps below. Each slot must have an actual procedure, source packet, sufficient legitimate inputs, working tools and an independently inspectable outcome before it becomes a task. The capability counts overlap; the ten primary outcomes do not. If a gate cannot be satisfied, keep that slot in research rather than replacing it with another generic guide.

| Primary outcome | Reserved slots | Required evidence and implementation | Evaluation beyond prose |
|---|---:|---|---|
| Complete official-form drafts | 3 | Actual official form and instructions, plus a fully specified official worked case or legitimately supplied case data. Use the original field identities and preserve source bytes. Implement appropriate PDF/workbook/browser editing for the actual format. | Reopen the produced file; check required fields, conditional sections, types, identifiers, totals, original-form integrity and readiness. Blank/partial drafts do not count. |
| Review and correct actual supplied cases | 2 | A genuine supplied dossier or documented official demonstration case with real artifacts and provenance. Determine whether it is correct; do not manufacture an error or invent missing citizen data. | Findings tied to the supplied artifact and rule; correct only justified defects, preserve valid content, identify missing evidence, and validate the corrected artifact. |
| Website discovery/navigation and extraction | 2 | Inspect actual public government pages and their links, controls and downloads. Use an actual browser interface. A retained HTML paragraph is insufficient. Prefer reproducible captures of real pages/assets where navigation is faithfully replayable; label replay limits. | Verify visited pages, chosen routes, obtained original files and resulting evidence. Keep discovery/retrieval separate from authenticated application submission. |
| Multi-stage preparation with session handoff | 2 | A genuine documented dependency plus two sessions. Session A leaves an inspectable artifact/state; session B starts without the old conversation and must recover the latest intent and evidence through the provided workspace. | Validate handoff contents, source bindings, latest revision, preserved unknowns and downstream outcome. Mere conversation length or saving a file earns no cross-session-memory credit. |
| Numerical rule application to legitimate inputs | 1 | Official rule and complete legitimate input case; at least one consequential calculation, unit, threshold or dependency must be resolved. Audit any answer already visible in the source and disclose that exposure. | Recomputable quantities with units and rounding; decisions must follow calculated values. Distinguish application of a rule from copying a published worked solution. |
| **Total** | **10** | **Source-qualified research reservations, not ten completed or guaranteed tasks.** | **All remain subject to human source/task review.** |

The three form slots should use distinct procedures and form structures; where real sources permit, include more than one format, such as an official PDF, workbook or browser form. Format variety is a sourcing preference, not permission to manufacture a missing form.

This distribution deliberately allocates no slot to a stand-alone generic summary. Sources, websites and country-specific requirements still determine which procedures qualify. Qatar and Kuwait remain in scope; Morocco and Kuwait are below the present country floor. Aim for at least four countries and several distinct procedure/authority clusters in this batch, without inventing equivalent procedures across jurisdictions or allowing a single authority's guides to dominate. A source gate takes precedence over a geographic quota.

## Overlapping capability requirements

At least six of the ten candidates should require three consequential, dependent operations—for example, discover the relevant form, reconcile its instructions with supplied data, produce the actual draft, inspect the saved result and correct a detected defect. Repeated page reads or a mandatory final save alone do not meet this requirement. Every candidate needs a short dependency diagram explaining why a later action cannot correctly be chosen before the earlier observation.

At least three should include a legitimate scope correction that changes an actual field, branch or artifact after meaningful work; both required stages must be evaluated. At least two should require a natural, agent-initiated clarification answered from finite supplied facts or recorded task-owner preferences. Do not hide information merely to force a question, and do not let an LLM simulator invent administrative rules or applicant details. The supplied answer must affect the valid outcome.

The two handoff tasks must test a fresh-session protocol. Within-session state tracking remains a separate, useful capability. Include at least two recovery instances covering two distinct mechanisms across the batch: one may reuse the current local lost acknowledgement; the other needs a real implemented local failure such as a stale-revision conflict with inspectable committed state. Label injected faults as benchmark mechanics. Neither mechanism establishes a government outage or an official transaction.

These thresholds are selection gates to verify before task registration, not capability counts already achieved. A task can contribute to several gates without becoming several independent tasks.

## Code and branch plan

Continue on `government-domain`. The reruns use frozen current inputs and grading. Keep new runtime work separate from those experiments and do not retrofit existing run snapshots.

| Work | Intended location | Why this location |
|---|---|---|
| Actual source bytes, capture metadata and source locks | `domains/government/resources/` and each scenario's existing source files | Preserve the established full-document method and provenance. |
| New form operations, where an actual format requires them | Shared workspace modules and paired `workspace_tools.json` / `workspace_tools.ar.json`; a distinct adapter if the interface is materially different | Reuse one implementation across tasks; do not create one custom tool per example. Do not add every tool to every task automatically. |
| Browser runtime | A separate shared browser profile under `domains/government/shared/`, with the necessary registry/runner integration | Current document tools cannot measure website navigation. Preserve the actual DOM/action/download trace and original page evidence. A static replay must not invent unavailable server behavior. |
| Clarification protocol | Runtime interaction handling and explicit per-task finite response data | Responses are legitimate inputs delivered in response to a consequential question, not unrestricted generated user facts. |
| Two-session handoff | Explicit runner support, exported workspace state and independent session records | The second session must genuinely lack the first conversation while retaining only the declared external state. |
| Task-specific requests, evidence criteria and artifacts | The existing per-scenario package layout | Keep private references and criteria out of model input. Provide natural Arabic requests without giving the procedure or answer away. |
| Capability evidence and current coverage | `scripts/audit_government_capabilities.py`, `capability_review_annotations.json`, `capability_audit.json`, `coverage_matrix.md` | Update observable counts when capabilities are implemented. Refresh hash-bound annotations after contract/interface changes. |

Browser and document-editing profiles must expose only their declared public resources and local draft state. Test that URLs, file paths and handoff imports cannot read private reference answers, evaluator files or another episode's state. Keep the same interface schema, access boundaries and budgets in Arabic/English tool conditions.

Implement and test one vertical example per missing runtime capability before populating more tasks with that profile. Browser tasks need working navigation and observable downloaded/output files; PDF tasks need actual field writes and reread verification; handoff tasks need two separate conversations. A proposed tool or diagram is not implementation evidence.

Validate the execution budget for each new interface before collecting model comparisons: required operations, artifact sizes, per-request waiting time and the complete episode limit must permit a valid solution. Declare those settings prospectively and keep them matched across tool languages. The current runner caps request timeouts at 180 seconds; a proposed 360-second Task 70 follow-up was rejected before an API call. Longer waits would require a separately tested runner change. Report transport timeouts and interaction-budget exhaustion separately from semantic correctness.

## Evaluation and complexity review

Separate five layers in reporting: infrastructure completion, tool/format compliance, citation-address validity, semantic evidence support, and the requested administrative outcome. The current citation checker enforces the published page/range syntax. A syntax error alone does not prove that a source claim is wrong. Any future acceptance of equivalent citation notation needs a declared general rule and separate evaluation provenance; do not silently regrade the current reruns to make a model pass.

Automatic checks should inspect actual saved bytes, fields, dependencies, delivered changes and observed state. Accept equivalent valid workflows and sufficient alternative citations. Human criteria judge legal/source support, completeness, Arabic and substantive complexity. Do not equate a long PDF, many tools, an unfamiliar country or model failure with a difficult valid task.

For every candidate, record: why the operations are necessary; what meaningful branch or correction changes the output; what state must be preserved; how a correct alternative solution is accepted; a failure control that targets the claimed capability; source/case lineage; and which parts still need human review. A completed software control proves implementability, not independent source correctness or benchmark admission.

## Gates before approaching 100

The current 69 packages are drafts, not 69 admitted complex-core items. The registered O3 count of eight cannot be credited as eight applicant-dossier tasks; [the audit](coverage_matrix.md) explains each case. Resolve that taxonomy before using deliverable totals for admission. Closely related tasks, shared sources and language variants remain linked, even when their outputs differ.

The original selection bands ask for at least 15 complete-form tasks and 15 application/dossier reviews. With zero verified coverage of either demand in the current contracts, that means 30 new qualifying tasks; retaining all 69 packages leaves only 31 slots. Consequently, the existing labels cannot justify claiming the original output bands are almost filled. Capability overlap within form/case tasks and explicit review of which existing drafts belong in the final core are necessary; otherwise those bands or the retained draft set must be revised openly.

Keep the target of 100 distinct, well-supported task families. If source and capability gates require replacing or downgrading a redundant draft, preserve its historical evidence and record the reason. Do not pad the total with wrappers or manufactured applicant records. Split allocation remains deferred, and Task 21 construction plus Task 30 Arabic API validation remain explicitly deferred.
