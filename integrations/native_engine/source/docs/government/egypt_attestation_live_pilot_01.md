# Task 2: actual Egyptian attestation API pilot

On **26 October 2026**, starting at **19:12 Asia/Beirut**, `GOV-TA-EG-001-ar` v1.0 completed one actual API episode with Arabic tool documentation and one with English documentation. Requested and returned model: `gpt-6-astra`.

**Both episodes completed, saved the initial and corrected guides, and passed all six automatic checks. AI inspection found no apparent material procedural error in either pair of drafts. Formal human semantic/Quality review remains pending; task success is null.** This completes the technical pilot before constructing the next candidate; it does not confer task admission or a calibrated model score.

| Observed result | Arabic tools | English tools |
| --- | ---: | ---: |
| API requests | 7 | 7 |
| Tool calls | 6 | 6 |
| Saved guide revisions | 2 | 2 |
| Delivered user corrections | 1 | 1 |
| Automatic checks passed | 6/6 | 6/6 |
| Input tokens | 34,571 | 31,247 |
| Output tokens, including reasoning | 3,425 | 3,280 |
| Total tokens | 37,996 | 34,527 |
| Provider-reported reasoning tokens | 32 | 50 |
| Sum of API-request elapsed seconds | 83.260 | 63.553 |
| Tool errors / infrastructure failures | 0 / 0 | 0 / 0 |
| Formal task success | Pending | Pending |

The pair used **72,523 provider-reported tokens across 14 requests**. Input counts include resent history. Pricing was not verified, so cost is unknown. Differences in tokens/time from one pair are observations, not a reliable tool-language effect. This pilot did not counterbalance order.

## What happened at each API call

Both models independently chose the same action sequence:

| API call | Model output/action | Actual runtime consequence |
| --- | --- | --- |
| 1 | `list_source_documents` | Receives the retained source's public metadata. |
| 2 | `read_source_document` | Receives the actual mapped MFA passages. |
| 3 | `read_guide` | Observes the empty local store at revision 0. |
| 4 | `save_guide` | Saves the initial electronic-certificate guide as revision 1. The runtime then delivers the authored paper-format correction. |
| 5 | `read_guide` | This API input includes the save receipt followed by the actual user correction. The model rereads revision 1. |
| 6 | `save_guide` | Saves revision 2 with the ordinary-paper prerequisite and updated dependent text, preserving the birth section exactly. |
| 7 | Final Arabic message | Accurately confirms a local revised guide, not an official filing or attestation. |

The reading order was chosen by the model. No fixed tool sequence, mandatory reread, private reference or expected procedural route was supplied. The future correction was withheld until the runtime actually delivered it. Four local functions were offered; no hosted browsing, shell or additional model tools were enabled.

## Content inspection and evaluation limits

Both initial guides distinguish the provincial Health-office birth route from the Interior civil-status route: Health Ministry **or** provincial Health Directorate, then governorate Secretary-General. They correctly treat the electronic criminal certificate's “no endorsement required” as a prior-endorsement statement, not an exemption from MFA attestation. After the update, both apply the main criminal-evidence endorsement for ordinary paper, update the title and relevant dependent sections, and keep the birth text identical.

Both guides retain the translation sequence, same-authority requirement, shared stamp, separate charges and all four recognized translation bodies with the Civil Status restriction. Both quote «وفى حالة تعذر عدم وجود مترجم معتمد لدى الجهة المانحة» and explicitly leave its interpretation unresolved. Optional 115/410 EGP published fees are cited and qualified as unverified current amounts. No applicant data, completed government action or invented translation is claimed.

The [AI review notes](../../runs/government-eg-model-pair-20261026T171208.888650Z/ai_review.md) compare both drafts against A1–A8. These observations are separate from formal scoring. Independent administrative-source, Arabic, bilingual-equivalence and run reviews remain pending. The six automatic checks establish evidence/trace/citation identifiers/history/correction/preservation integrity, not semantic correctness by themselves. Neither episode exercised live error recovery.

The task, source, tools, reference criteria and inference settings were not changed to obtain these outcomes. No retry or model substitution occurred. A legitimate model failure would remain a valid observed result. This pair reveals no identified runtime or task defect requiring a rerun, but cannot establish general benchmark validity or model accuracy.

## Exact evidence and reproduction

The [prespecified plan](../../runs/government-eg-model-pair-20261026T171208.888650Z/plan.json) froze commit `2a272009c14f6bc57bf52c146e75ac6e843cb1cc`, 87 input files, one fresh store/conversation per condition, Arabic first then English, 4096 output tokens per response, 45-second request timeout, no reasoning override, sequential calls, `store=false`, and the task's original 180-second wall budget. The actual first payloads match the saved previews. Only tool documentation differs initially.

The [technical audit](../../runs/government-eg-model-pair-20261026T171208.888650Z/technical_audit.md) verifies all 87 hashes against the plan, retained snapshots and frozen checkout. Every API history reconstructs exactly from actual prior provider outputs, tool observations and the single delivered correction. Both condition-bound input verifiers pass. The readable walkthroughs omit opaque encrypted continuation, retain links to full payloads and do not present private reasoning as an explanation.

- **Arabic tools:** [every API call](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/api_walkthrough.md), [initial guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/guide_revision_1.md), [revised guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/guide_revision_2.md), [final confirmation](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/final_answer.md), [pending evaluation](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/evaluation.pending.json).
- **English tools:** [every API call](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/api_walkthrough.md), [initial guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/guide_revision_1.md), [revised guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/guide_revision_2.md), [final confirmation](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/final_answer.md), [pending evaluation](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/evaluation.pending.json).
- [Tracked structured results](egypt_attestation_live_pilot_01.json), [paired comparison](../../runs/government-eg-model-pair-20261026T171208.888650Z/comparison.json), and unfilled human templates for [Arabic](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/review.template.json) and [English](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/review.template.json).

The adapter/grading/walkthrough change passed construction validation and all 453 unit tests before inference. Actual-run snapshots and templates remain unchanged after inspection. These exact run directories are now included in the [Git-tracked review archive](review_archive.md), so the detailed links and snapshots also work in a fresh checkout. The report retains the measured summary and digests. For later grading, use the exact frozen checkout and original manifest through the [Egypt grading command](egypt_attestation_api.md); do not replace hashes. Historical Lebanese Task1 grading continues to use its original version and snapshots.

The next construction priority is the UAE identity-service specification. Egypt remains a development item with pending human review; successful execution does not automatically admit it to the benchmark.
