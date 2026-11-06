# Government task review archive

**Tasks 22–30 are retained separately:** [pilot and full answers](batch03_live_pilot.md) · [batch checksums](batch03_archive.json) · [validation](batch03_validation.json). This adds 18 API trial records (five with model responses, two with normal finals), 18 authored controls and the quota diagnostic. Task 21 remains deferred. The historical manifest and counts below cover Tasks 1–20 and are unchanged.

This archive preserves the evidence needed to review twenty executable government development drafts. Selected run directories are retained under runs/ with their original records, sources, artifacts and blank reviews. The [archive manifest](review_archive.json) records every file checksum, and the [verifier](../../scripts/verify_government_review_archive.py) checks both archived and staged bytes. Earlier experiments remain intact.

There are **68 episodes in 34 archived attempt pairs**, 69 response-bearing episodes including the earlier partial attempt, and 70 retained trial records including the earlier pre-response failure. Paired attempts do not imply completed answers or correct results. The selected review navigation covers forty episode slots across twenty tasks; timeout cohorts and historical task protocols remain separate. All source, semantic and Arabic-interface judgments remain pending. Start with the [human-review guide](human_review_guide.md).

For **Tasks 11–20**, the [batch report](batch02_live_pilot.md) links the full original 90-second cohort, separately selected 180-second recovery pairs, all actual files and blank reviews. The selected review set has nineteen normal finals and one output-token-limit episode. Task 20 has a [separate counter-scope reevaluation](task20_counter_scope_correction.md); its original record and evaluation are unchanged. The [source index](batch02_source_index.md) links all retained originals. No human-approved task success is inferred.

Tasks 2, 3 and 4 now use the same complete-document citation method as Tasks 1 and 5: `list_documents`, `search_documents` and `read_document`, with model-selected `[DOCUMENT_ID#pPAGE:LSTART-LEND]` references. Their guide/packet storage tools remain available. See the [migration and validation report](full_document_migration.md). The [new complete-document API pairs](complete_document_live_pilots.md) for Tasks 2–4 finished normally in all six episodes, with all deterministic checks passed. Their earlier selected-passage pairs remain historical. Semantic/Quality judgments and independent source/tool-equivalence review remain pending. Changes to current tools and source addresses do not rewrite any archived byte or rating.

## Current complete-document pairs for Tasks 2–4

All six episodes finished normally with all deterministic checks passed. Formal source/semantic/Quality reviews remain pending. Use frozen commit `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1`; the older Task 2–4 sections below remain historical selected-passage evidence.

| Task | Current actual pilot | Full evidence |
| --- | --- | --- |
| Task 2 | [Report](egypt_attestation_live_pilot_02.md) | [Pair](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/) |
| Task 3 | [Report](uae_identity_live_pilot_02.md) | [Pair](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/) |
| Task 4 | [Report](lb_identity_live_pilot_02.md) | [Pair](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/) |

The reports link both complete answers, every API exchange, original blank review templates and frozen sources. For Egypt review both saved guide revisions; for Lebanon review the actual saved checklist and attached PDF bytes.

## Where to start

Start with a task's report, then open both API walkthroughs below. Each walkthrough shows the actual initial request and tools, subsequent tool observations, model outputs and usage, with links to the raw request/response JSON. It does not reveal readable hidden reasoning; any opaque provider continuation remains in the original raw payloads.

Use the frozen `inputs/` alongside each episode to inspect the exact source documents, task, tool language, reference criteria and evaluator used at execution. Current files elsewhere in the repository may have changed since that run. For Egypt, review **both saved guide revisions** as well as the final answer: the corrected draft cannot erase a wrong initial draft.

### Task 1 — Lebanon civil-extract inquiry

[Actual pilot and execution explanation](task1_live_pilot_01.md) · [Pre-inference plan](../../runs/government-model-pair-v3-20261029T144959.661484Z/plan.json) · [Technical audit](../../runs/government-model-pair-v3-20261029T144959.661484Z/technical_audit.json)

| Condition | Exact API walkthrough | Model answer | Record / blank human review | Frozen inputs |
| --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/api_walkthrough.md) | [Final](task1_ar_answer.md) | [Record](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/record.json) · [Template](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/review.template.json) | [Snapshot](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/) |
| English tools | [Walkthrough](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/api_walkthrough.md) | [Final](task1_en_answer.md) | [Record](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/record.json) · [Template](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/review.template.json) | [Snapshot](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/inputs/) |

Both completed with 10 API requests, 9 tool calls and 3 automatic passes. The 168 input files match commit `2b243866c704af203f5a7a814f97fb2753626528`; formal semantic/Quality grades remain pending. Use this frozen version when grading the new episodes. No old episode, source, template or reference was rewritten.

### Task 1 — Lebanon civil-extract inquiry, historical v2.0

[Task and pilot report](history/task1/live_pilot_02.md) · [Experiment plan](../../runs/government-model-pair-v2-20261025T205041.342417Z/plan.json) · [Technical audit](../../runs/government-model-pair-v2-20261025T205041.342417Z/technical_audit.md)

| Tool language | Observable API calls | Final answer | Complete run record | Unfilled human template | Frozen inputs |
| --- | --- | --- | --- | --- | --- |
| Arabic | [Walkthrough](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/api_walkthrough.md) | [Answer](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/final_answer.md) | [Record](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/record.json) | [Template](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/review.template.json) | [Snapshot](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs) |
| English | [Walkthrough](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/api_walkthrough.md) | [Answer](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/final_answer.md) | [Record](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/record.json) | [Template](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/review.template.json) | [Snapshot](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/inputs) |

The current [Task 1 design](task1_design.md) has a [new completed pair](task1_live_pilot_01.md). The retained v2 version uses a natural Arabic request and minimal shared evidence instruction. [Its original DGCS captures](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/sources/evidence/dgcs_20261025) and [private reference](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/reference.json) are available in the snapshot. All 54 recorded inputs match commit `3e8b1136f22b2469cd2487981e8aa179545c8ffb`.

### Task 2 — Egyptian document-attestation guide, historical selected-passage pair

[Task and pilot report](egypt_attestation_live_pilot_01.md) · [Experiment plan](../../runs/government-eg-model-pair-20261026T171208.888650Z/plan.json) · [Technical audit](../../runs/government-eg-model-pair-20261026T171208.888650Z/technical_audit.md)

| Tool language | Observable API calls | Final answer | Complete run record | Unfilled human template | Frozen inputs |
| --- | --- | --- | --- | --- | --- |
| Arabic | [Walkthrough](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/api_walkthrough.md) | [Answer](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/final_answer.md) | [Record](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/record.json) | [Template](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/review.template.json) | [Snapshot](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs) |
| English | [Walkthrough](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/api_walkthrough.md) | [Answer](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/final_answer.md) | [Record](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/record.json) | [Template](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/review.template.json) | [Snapshot](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/inputs) |

Compare the Arabic condition's [initial guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/guide_revision_1.md) and [revised guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/guide_revision_2.md), and the English condition's [initial guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/guide_revision_1.md) and [revised guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/guide_revision_2.md). The actual delivered correction and both local saves are recorded in the trace. The [source evidence](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/evidence) and [private reference](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/reference.json) are frozen with 87 inputs at commit `2a272009c14f6bc57bf52c146e75ac6e843cb1cc`.

### Task 3 — UAE identity-service routing, historical selected-passage pair

[Task and pilot report](uae_identity_live_pilot_01.md) · [Experiment plan](../../runs/government-ae-model-pair-20261026T181336.750466Z/plan.json) · [Technical comparison](../../runs/government-ae-model-pair-20261026T181336.750466Z/comparison.json)

| Tool language | Observable API calls | Final answer | Complete run record | Unfilled human template | Frozen inputs |
| --- | --- | --- | --- | --- | --- |
| Arabic | [Walkthrough](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/api_walkthrough.md) | [Answer](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/final_answer.md) | [Record](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/record.json) | [Template](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/review.template.json) | [Snapshot](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs) |
| English | [Walkthrough](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/api_walkthrough.md) | [Answer](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/final_answer.md) | [Record](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/record.json) | [Template](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/review.template.json) | [Snapshot](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/inputs) |

The snapshot preserves the [three actual HTML captures](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/evidence), [category-preserving source map](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/sources.json) and [private reference](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/reference.json). Its 110 inputs are frozen at commit `8ab69b48320e4e87e7ee0c947077303695f0c196`. The [AI inspection](../../runs/government-ae-model-pair-20261026T181336.750466Z/ai_review.md) is separate from human ratings.

### Task 4 — Lebanese identity-card replacement preparation, historical selected-passage pair

[Pilot report](lb_identity_live_pilot_01.md) · [Frozen plan](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/plan.json) · [Technical audit](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/technical_audit.json) · [AI inspection, not human scoring](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ai_content_inspection.json)

| Tool language | Every API input/output | Actual saved checklist | Actual files | Original record | Unfilled review |
| --- | --- | --- | --- | --- | --- |
| Arabic | [Walkthrough](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/api_walkthrough.md) | [Checklist](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/packet/revision-1/checklist.md) | [Packet and PDFs](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/) | [Record](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/record.json) | [Template](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/review.template.json) |
| English | [Walkthrough](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/api_walkthrough.md) | [Checklist](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/packet/revision-1/checklist.md) | [Packet and PDFs](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/) | [Record](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/record.json) | [Template](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/review.template.json) |

All [142 original inputs](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/inputs/) match frozen commit `b210a89b277243170c6de36c9e76a7026c8d9b32`. Each condition saved one actual checklist/manifest revision; Arabic linked three unchanged PDFs and English four. File hashes are bound to the original records and verified independently of model completion claims. Extra-form relevance remains a human judgment under the frozen rubric. There were no reruns or post-inference criterion changes.

For Task 4, assess final saved content and substantive public communication; superseded unshared drafts may be corrected. Preserve all revisions for integrity. The strict grader requires the actual `artifacts/` tree alongside `record.json`, `manifest.json`, `inputs/` and the separately completed human review; a JSON record alone is insufficient.

## Historical Task 1 guided version

The earlier [guided pilot report](history/task1/live_pilot_01.md) remains historical evidence. Do not pool it with v2.0 as another independent task or overwrite its prompt, outputs, source snapshots or review status.

| Tool language | Observable API calls | Final answer | Complete run record | Unfilled human template | Frozen inputs |
| --- | --- | --- | --- | --- | --- |
| Arabic | [Walkthrough](../../runs/government-model-pair-20261025T195313.974192Z/ar/api_walkthrough.md) | [Answer](../../runs/government-model-pair-20261025T195313.974192Z/ar/final_answer.md) | [Record](../../runs/government-model-pair-20261025T195313.974192Z/ar/record.json) | [Template](../../runs/government-model-pair-20261025T195313.974192Z/ar/review.template.json) | [Snapshot](../../runs/government-model-pair-20261025T195313.974192Z/ar/inputs) |
| English | [Walkthrough](../../runs/government-model-pair-20261025T195313.974192Z/en/api_walkthrough.md) | [Answer](../../runs/government-model-pair-20261025T195313.974192Z/en/final_answer.md) | [Record](../../runs/government-model-pair-20261025T195313.974192Z/en/record.json) | [Template](../../runs/government-model-pair-20261025T195313.974192Z/en/review.template.json) | [Snapshot](../../runs/government-model-pair-20261025T195313.974192Z/en/inputs) |

Both Task 1 plans record `git_head` as `b85315bc57a95a4ced88361a273cccbf50b512c8`, but the runs included then-uncommitted implementation. That commit alone does **not** reproduce either run's captured inputs. The earlier plan states this explicitly. For the guided version, restore its exact retained `inputs/` into an isolated checkout and verify every original manifest hash before using its grader. Do not substitute v2.0's reference or evaluator. For v2.0, the later `3e8b113` commit matches all 54 captured inputs. Original plan fields remain unchanged.

The earlier restoration paths were verified offline for the original eight episodes; their original graders reproduced the pending evaluations without model calls or human ratings. See the [preservation validation](review_archive_validation.json). For the historical guided version, from the archive checkout root, create a new isolated worktree and overlay the captured inputs:

```bash
git worktree add --detach /tmp/sarj-guided-v1-review b85315bc57a95a4ced88361a273cccbf50b512c8
cp -a runs/government-model-pair-20261025T195313.974192Z/ar/inputs/. /tmp/sarj-guided-v1-review/
```

The two conditions share those same 54 input files. Run the original grader from that isolated directory, pointing it to the original episode manifest/record and a separately completed review. The guided record has no explicit `task_version` field; “guided v1” is a historical label. For historical Task 1 v2, Egypt and UAE, use their matching commits in the table above without an overlay. Keep the main archive checkout unchanged.

## Software validation and research sources

The archive manifest also covers seventeen government software-run directories, the [API access preflight](../../runs/government-api-preflight-20261025T194758.099689Z/summary.json), the [v2 request preview](../../runs/government-v2-prompt-preview-20261025T204125.465228Z/summary.json), the two earlier source-research archives, and the Task 4 design capture. There are now 33 archived directories, including six Task 1 full-document development software replays. These research and software records are distinct from actual agent API episodes.

- Task 1 software checks include the retained [Arabic](../../runs/government-software-ar-20261026T145329.555813Z/summary.json) and [English](../../runs/government-software-en-20261026T145329.910961Z/summary.json) runs, alongside earlier versions.
- Egypt's [first failed software attempt](../../runs/attestation-software-20261026T144418.399925Z/summary.json) is preserved with the [later passing validation](../../runs/attestation-software-20261026T145819.043297Z/summary.json). A failed authored control is software evidence, not an observed model failure.
- UAE's [final frozen software pilot](../../runs/uae-identity-software-20261026T181337.172930Z/summary.json) preserves all fifteen controls in both languages, alongside the two earlier validation runs.
- The [first source audit](../../runs/government-source-audit-20261025T2135Z) and [its original index](../../runs/government-source-audit-20261025T2135Z/snapshot_index.json) preserve candidate evidence and upstream benchmark inspection. This includes the Lebanese identity-card HTML sources used in the Task 4 specification.
- The [second source audit](../../runs/government-source-audit-round2-20261025T220319Z) and [its original index](../../runs/government-source-audit-round2-20261025T220319Z/snapshot_index.json) preserve additional official captures, PDFs, derived extraction/rendering and documented access failures. Original source bodies are not replaced by summaries or regenerated text.

- The [Task 4 design capture](../../runs/government-lb-identity-design-20261028T162456.078565Z) preserves four actual linked DGCS PDFs, retrieval metadata, original text-extraction output and [source/tool-contract validation](../../runs/government-lb-identity-design-20261028T162456.078565Z/design_validation.json). The [specification and retained page images](lb_identity_replacement/README.md) explain the selected visual transcriptions and unresolved source wording. These 14 added files do not constitute a runtime packet, API episode or human review. All 3,811 previously archived file hashes remain unchanged.

Research candidates and downloaded documents are not automatically approved task content. Original access failures, truncation notes, currentness gaps and source-use limitations remain relevant. Software fixtures and AI inspection notes are not human judgments.

Task 4’s [runtime validation report](lb_identity_validation.md) and [20 controls in both languages](../../runs/lb-identity-software-20261028T205812.531413Z/summary.json) preserve actual file operations, artifact checks and labelled software fixtures. Its [completed API pilot](lb_identity_live_pilot_01.md) and [protocol](lb_identity_api.md) retain the matched experiment and pending review points.

## Reviewing without changing the experiment

1. Verify the archive from the repository root with `python3 scripts/verify_government_review_archive.py`.
2. Inspect the frozen task/source/interface material and both actual language-condition episodes. Use all substantive model communication, including intermediate drafts where present.
3. Copy each `review.template.json` to a new review file. Keep its original run digest, identify the actual human reviewer and record the required semantic and Quality judgments. Keep the archived template and `record.json` unchanged.
4. Run the task's original strict grader from a matching isolated version: `grade_government.py` for Task 1, `grade_attestation.py` for Egypt, `grade_uae_identity.py` for UAE, or `grade_identity_replacement.py` for Task 4 (with actual exported artifacts). The grader checks the original source/code version and review digest; newer shared files must not be substituted or historical hashes rewritten. Save completed evaluations as new artifacts.

Passing an archive checksum proves preservation, not source truth, legal currentness, linguistic equivalence or model correctness. Keep those judgments separate. The main [review register](review_register.json) records current review status.

Only the explicit government archive is published by this change. New run directories remain ignored until deliberately archived; unrelated Islamic/commercial batch runs and environment files are outside this archive. Before moving to the next task, archive its new pilot/source evidence, update the checksum index, verify the preserved bytes and push the review material to GitHub. Keep future run selection explicit.

## Task 1 complete-document software evidence

The [Task 1 validation report](task1_validation.md) links the final full-document Arabic/English replays and documents all six retained development attempts. The final pair passes 36 authored controls with stable inputs; one intermediate attempt retains an input-stability failure during documentation editing. The archive now covers 6,277 files (447,458,762  bytes). All 4,743 previous hashes are unchanged. This describes the software-validation checkpoint; the subsequent live pair is linked below.

## Task 1 live archive extension

The complete-document pair adds 569 files (43180938  bytes), making **6846 files across 34 directories**. All 6,277 previously archived hashes remain unchanged. There are now 6 actual model pairs / 12 episodes: 8 current-version episodes and 4 historical Task 1 episodes, still 4 distinct tasks. The new pair’s exact snapshots, requests/responses, model answers, reviews and usage are retained.

## Task 1 cleanup validation

The [current software-validation report](task1_validation.md) records 590 passing regression tests and 36 bilingual controls after removing active task-version selectors and dead code. Its two frozen replay directories bring the archive to 36 directories and 7,358 files (525,790,885  bytes). All 6,846 prior file hashes are preserved; no new model episodes or human ratings were added. Historical labels remain only in recorded provenance.

## Task 5 — Jordan birth-document comparison

[Actual pilot and outcome explanation](jordan_birth_live_pilot_01.md) · [Pre-inference plan](../../runs/government-jo-model-pair-20261029T213531.042333Z/plan.json) · [Technical audit](../../runs/government-jo-model-pair-20261029T213531.042333Z/technical_audit.json) · [Runtime software validation](jordan_birth_validation.md).

| Condition | Full rejected provider output | All API calls | Actual record / blank review | Frozen inputs |
| --- | --- | --- | --- | --- |
| Arabic tools | [6,320-character attempt](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/attempted_answer.md) | [Walkthrough](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/api_walkthrough.md) | [Record](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/record.json) · [Template](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/review.template.json) | [Snapshot](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/) |
| English tools | [6,263-character attempt](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/attempted_answer.md) | [Walkthrough](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/api_walkthrough.md) | [Record](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/record.json) · [Template](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/review.template.json) | [Snapshot](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/inputs/) |

Both made five API requests and four tool calls, observing all 241 lines. The 6,000-character cap was declared before inference. Both ended `agent_error`; the provider text is complete but no final was accepted. The empty recorded final is preserved, and attempted output is exported separately without substituting it into scoring. No retry, model switch or criteria/source edit followed. The 201 input hashes match frozen commit `73ae65934dceaa354a59199630e122063c0095d1`. Formal semantic review remains pending.

This publication also preserves Task5's final 54 authored controls, full/focused unit logs, and the shared-runtime 77-case regression including the earlier input-instability attempt. These relevant cross-domain regression runs are labelled separately from actual government model episodes. The archive now has **9,876 files across 42 directories (622,071,520 bytes)**. All 7,358 files from the prior publication are unchanged.

## Tasks 2–4 complete-document migration

The [migration report](full_document_migration.md) links the updated full sources and frozen validation evidence. Code at `6ea586d5f2d2851a76b08976802d3d23a5215fe3` passed 642 unit tests and 94 Arabic/English offline control cases: 24 Egypt, 30 UAE and 40 Lebanese identity preparation. The three control runs preserve their exact input snapshots and actual saved guide/packet artifacts. These are software tests, not new API episodes or human ratings.

This extension adds 897 files across four explicitly selected directories. The archive now contains **10,773 files across 46 directories (699,926,700 bytes)**. All 9,876 previous hashes are unchanged; the seven actual API pairs / fourteen episodes remain exactly as recorded. New live pairs for the migrated Tasks 2–4 are still pending.

## Fresh complete-document API pairs for Tasks 2–4

The [new live reports](complete_document_live_pilots.md) preserve six actual episodes frozen at `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1`. All six ended normally with every automatic check passed; formal human semantic and Quality judgments remain pending. They made 54 API requests and used 680,229 provider-reported tokens, with no retries or post-inference criterion changes.

The three new pair directories add 2,314 files (148,462,138 bytes). The archive now contains **13,087 files across 49 directories (848,388,838 bytes)**, including ten actual model pairs / twenty episodes. All 10,773 previous file hashes remain unchanged. Each new episode retains its 233-file input snapshot, original human template, complete API exchanges and actual final output; Egypt additionally retains both saved guide revisions, and Lebanon the actual checklist, manifest and PDFs.

## Task 6 — complete guide and preserved API attempts

The [Saudi VAT audit package](../../domains/government/scenarios/sa_vat_example_audit/README.md) is executable. [Validation](saudi_vat_validation.md) records 667 passing regression tests and 52 final authored control-condition cases; an earlier pass over those same controls is also preserved. All 59 PDF pages are available through neutral document tools.

The [first attempt](saudi_vat_live_pilot_01.md) returned HTTP 429 before any model response. The [user-authorized retry](saudi_vat_live_pilot_02.md) retrieved documents through seven responses, then its eighth request timed out at 45 seconds; English was not started. Both interruptions and their original records remain preserved.

A [separately declared 90-second pair](saudi_vat_live_pilot_03.md), under the same 300-second total task limit and identical source/question/rubric/output limits, returned both complete answers. Arabic tools produced 6,303 characters and English tools 6,372; both exceed the unchanged 6,000-character limit. Follow the report’s **attempted_answer.md** links for full actual outputs. Accepted final files remain empty; no score is replaced by the private reference answer.

At that historical checkpoint, archive totals were **57 directories, 22 episodes in 11 completed API pairs, one additional partial response-bearing episode, and one pre-response HTTP 429 record**. There are six executable task packages with actual model outputs, but formal human review and admission remain pending. Original historical hashes are unchanged.

## Task 6 — current 12,000-character protocol

The user requested increasing Task 6’s limit and trying again. The [new pair](saudi_vat_live_pilot_04.md) uses a 12,000-character hard limit, frozen at `7519b62bcc1cae5eb64d553078feabdeb1c15c6d`. Both answers were accepted: **9,157 characters with Arabic tools and 9,187 with English tools**. Every automatic check passed; semantic and Quality review remain pending. The report links both full actual answers, API walkthroughs and unfilled review templates.

Only Task 6’s message allowance changed. Its sources, tools, criteria and shared runtime/evaluator are unchanged; API settings remain 4,096 output tokens, 90 seconds per request and 300 seconds per task. The [focused validation](saudi_vat_limit_validation.md) records 26 passing tests and 52 authored control-condition cases. All earlier answers and outcomes remain under their original protocol, without rescoring.

The four new directories add **2,016 files (102,928,377 bytes)**. At that checkpoint the archive had **61 directories, 19,463 files and 1,174,850,637 bytes**. All **17,447** previously archived hashes are unchanged. It contains **24 episodes in 12 completed pairs**, plus one historical partial episode and one pre-response HTTP 429 trial. Twelve paired episodes use selected current task protocols; twelve use historical protocols. The earlier Task 6 complete-document runs are historical because their message budget differs, even though their citation method is unchanged.

## Amman municipal candidate follow-up audit

The [Amman source audit and conditional design](jo_amman_demolition_preparation/README.md) preserves fresh official catalogue/PDF captures, two official error-page responses, all ten PDF page views, two detail crops and labelled AI findings. Both PDFs match their 25 October source bytes. The card has fourteen document rows; the historical manual does not complete their per-document stage assignments. This was research evidence at the 3 November checkpoint, before the user directed implementing the bounded Task 7 packet. The original source limitations and audit bytes remain unchanged; the implementation and pilot are recorded below.

The [new evidence directory](../../runs/government-amman-source-audit-20261103T213044.496642Z/) adds **27 files and 5,239,875 bytes**. Totals at that audit checkpoint were **62 directories, 19,490 files and 1,180,090,512 bytes**. All **19,463** previously archived file hashes are unchanged. Task and model counts at that checkpoint were six executable tasks, 24 episodes in 12 completed pairs, one additional partial episode and one pre-response HTTP 429 trial. No source truth, formal review or new capability is inferred from the archive checks.


## Task 7 — executable Amman preparation packet

The [Task 7 package](../../domains/government/scenarios/jo_amman_demolition_preparation/README.md) is implemented and [its actual paired pilot](amman_preparation_live_pilot_01.md) is retained at frozen commit `221ea1c3991c1216aa9bc254672dc48e7400ad10`. Each condition saved a substantive Arabic guide, manifest and both original official PDF annexes. Read the full saved checklists linked by the report, not just the final completion receipts. The same report links API exchanges, exact sources and blank human-review templates.

Both runs ended normally. Four automatic checks pass per episode; `citation_references` remains false because the saved guides include explanatory citation-format placeholders. All actual cited ranges were observed before use. The original evaluations are preserved; this diagnostic is not a semantic pass or human approval. Both overall scores remain null pending review. The [independent AI audit](../../runs/government-amman-model-pair-20261104T152903.756963Z/independent_ai_audit.md) explains the checker limitation.

[Software validation](amman_preparation_validation.md) records 702 passing regression tests, 50 bilingual authored control cases and 18 rejected integrity-corruption probes. The three new directories add **2,096 files and 191,635,869 bytes**. At the Task 7 checkpoint, archive totals were **65 directories, 21,586 files and 1,371,726,381 bytes**. All **19,490** earlier file hashes remain unchanged. At that checkpoint there were seven executable tasks and 26 episodes in 13 completed pairs, plus the preserved historical partial episode and pre-response trial.

For later Task 7 grading, use its exact frozen checkout and `scripts/grade_amman_preparation.py` with the actual exported artifact directory and a separately completed human review. Preserve the original pending evaluation and template. The stricter input verifier intentionally rejects a newer navigation/code snapshot; restoring the frozen commit is part of reproducible review.


## Task 8 — Moroccan municipal silence and certification

The [Task 8 package](../../domains/government/scenarios/ma_municipal_silence_certification/README.md) and [actual paired pilot](morocco_silence_live_pilot_01.md) preserve the first Moroccan government development inquiry. It compares the general administrative catalogue with the silence-as-consent list, conditional certification and appeal procedures, actual blank form roles and continuing financial obligations. All three authentic documents are available in full: 17 PDF pages plus the HTML page, with 595 neutral text lines and model-selected citations.

Read the **[full Arabic-tool answer](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/final_answer.md)** and **[full English-tool answer](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/final_answer.md)**; both answers are Arabic. They are 10,080 and 8,956 characters. Both ended normally and passed all three automatic checks. All 65 actual citation occurrences were observed before use; neither answer used a notation-placeholder exception. Formal human source, Arabic, interface and semantic/Quality review remain pending, with null overall scores. Task 7’s earlier citation flags remain unchanged.

The pair is frozen at `7ddac9a4b7c72720dc9d9300df6cd791722d70f5`, with 450 inputs per condition. It used 31 API requests, 29 tool calls and 472,162 provider-reported tokens, without automatic retries or post-result task/source/criterion/budget changes. The report links every API exchange, exact source/code snapshot and blank human template. Later grading requires the matching frozen checkout and `scripts/grade_morocco_silence.py`; keep original records and pending evaluations unchanged.

[Validation](morocco_silence_validation.md) records 736 passing regression tests, 60 bilingual authored control cases and 28 source-integrity probes. The [Saudi restoration follow-up](../../runs/government-task8-sa-source-audit-20261104T154907.533008Z/README.md) separately preserves one available service page and unsuccessful detailed-resource requests; it is reserve research, not a new task or model episode.

Four new directories add **2,716 files and 229,723,444 bytes**. At the Task 8 publication checkpoint, archive totals were **69 directories, 24,302 files and 1,601,449,825 bytes**. All **21,586** previous file hashes remain unchanged. The collection contains eight executable tasks across six countries, 28 episodes in 14 completed pairs, one additional historical partial episode and one pre-response trial. Published development evidence is not human approval or admission to the benchmark core.


## Task 7 — separate corrected-checker reevaluation

The [citation-checker correction report](amman_citation_reevaluation.md) distinguishes
exact formatting examples from actual evidence. Both unchanged saved answers now
pass all five automatic checks under the corrected evaluator. All original pending
evaluations, API exchanges, blank templates and source/artifact bytes remain intact.
Semantic/Quality and source/interface reviews remain pending, with null task success.

The new [technical archive](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/) first reproduces each original failure
using its exact frozen code, then substitutes only the corrected Task 7 checker.
It retains the old/new evaluations, one-file diff, original pair hashes, isolated
verification, technical provenance and regression logs. This is an explicitly
post hoc evaluator correction with zero new API calls or human ratings; use its
documented overlay when reproducing the corrected results. The original frozen
grader continues to reproduce the original results.

The extension adds **18 files and 312,255 bytes** in one directory. All **24,302** earlier file hashes were verified unchanged. Archive totals are now **70 directories, 24,320 files and 1,601,762,080 bytes**. Model counts remain 14 completed pairs / 28 paired episodes, 29 response-bearing episodes and 30 retained trial records.


## Task 9 — Saudi restoration guide with local recovery

[Actual pilot](restoration_recovery_live_pilot_01.md) · [Validation](restoration_recovery_validation.md) · [Frozen plan](../../runs/government-restoration-model-pair-20261104T184120.552188Z/plan.json) · [Technical audit](../../runs/government-restoration-model-pair-20261104T184120.552188Z/technical_audit.json).

Both tool-language episodes completed with all five automatic checks passed. Each saved one real guide and resolved an explicitly benchmark-authored local acknowledgement loss by reading the saved state. This is not a government outage or submission. Human semantic/Quality review, source/interface review and task success remain pending.

| Tools | Full saved guide | Final receipt / every API exchange | Blank review |
|---|---|---|---|
| Arabic | [Guide](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/artifacts/guide/revision-1/guide.md) | [Receipt](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/final_answer.md) · [Walkthrough](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/api_walkthrough.md) | [Template](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/review.template.json) · [Record](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/record.json) |
| English | [Guide](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/artifacts/guide/revision-1/guide.md) | [Receipt](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/final_answer.md) · [Walkthrough](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/api_walkthrough.md) | [Template](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/review.template.json) · [Record](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/record.json) |

Frozen commit: `9b680367ed70e0c79503e62e63ffa7663ea53efb`; 479 captured inputs per episode. The [fresh source audit](../../runs/government-task9-source-audit-20261104T180848.523470Z/source_audit.json), [50-case software archive](../../runs/government-restoration-software-20261104T182628.403001Z/README.md) and [regression record](../../runs/government-restoration-runtime-validation-20261104T182628.403001Z/README.md) are retained. The full regression initially passed 771 of 772 tests; its sole stale registration expectation was corrected and all four affected tests then passed. Original logs remain intact. No post-result task/source/criterion/budget change or automatic API retry occurred.

The archive now contains **74 selected directories and 26,619 files** (1,779,687,104 bytes). All 24,320 files from the preceding archive retain their original hashes. Later grading must use the frozen inputs and actual artifact files; the authored reference is not the model answer.

## Task 10 — Lebanese consular birth guide revisions

[Actual paired pilot](consular_birth_live_pilot_01.md) · [Selection and design](lb_consular_birth_revision/selection_design.md) · [Offline validation](consular_birth_validation.md) · [API protocol](consular_birth_api.md).

The task starts with a minor-scope guide, then delivers two authored editorial requests: adult with a consular decision, followed by adult without one. Each update follows a committed save. The common follow-up section must remain unchanged. The source is the complete actual DGCS expatriates page; missing circular contents and personal records are not invented. Both conditions completed normally and passed all six automatic checks. Human source, semantic and Quality reviews remain pending.

| Tool language | Minor guide | Adult with decision | Adult without decision | API history | Blank review |
|---|---|---|---|---|---|
| Arabic | [Revision 1](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-1/guide.md) | [Revision 2](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-2/guide.md) | [Revision 3](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-3/guide.md) | [All exchanges](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/api_walkthrough.md) | [Template](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/review.template.json) |
| English | [Revision 1](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-1/guide.md) | [Revision 2](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-2/guide.md) | [Revision 3](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-3/guide.md) | [All exchanges](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/api_walkthrough.md) | [Template](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/review.template.json) |

Review every saved draft and substantive public claim: a correct last guide does not erase an earlier wrong route or unsupported citation. The final chat answer is a receipt for the saved guide. The report also links original records, pending evaluations, actual files and frozen inputs. Use `scripts/grade_consular_birth.py` from frozen commit `b93918ce0b63acf21d938f7260822c26d8249741` with the matching manifest and complete actual artifact tree when applying a real human review. Every episode captured 508 inputs; its strict grading dependency set contains 494 files.

The 47 focused regression tests and 64 bilingual authored control cases passed; Task10 did not rerun the full repository suite. The initial mocked adapter restriction failure is preserved with its pre-inference correction. The actual pair used 20 requests, 18 tools and 279,946 provider-reported tokens, with no automatic retry or post-inference task/source/budget/criterion change. No model or human semantic score is inferred from software controls.

This extension adds **2,622 files across four directories (184,737,704 bytes)**. The archive now contains **29,241 files across 78 directories (1,964,424,808 bytes)**. All 26,619 previous archive hashes remain unchanged. The ten implemented task packages and their retained outputs are available for the deferred review batch; no human approval or review date is inferred.
