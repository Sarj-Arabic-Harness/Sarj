# Tasks 2–4: live tests of complete-document citations

All **six actual `gpt-6-astra` episodes** finished normally and passed their automatic execution/evidence checks. The Arabic and English tool conditions used the same sources, task wording, executable schemas and budgets. **Human semantic and Quality review is still pending; these are not six formally graded successes.**

| Task | Arabic requests / tools | English requests / tools | Automatic checks per episode | Full outputs and traces |
| --- | ---: | ---: | ---: | --- |
| 2 — Egyptian attestation guide | 8 / 7 | 8 / 7 | 6 passed | [Open report](egypt_attestation_live_pilot_02.md) |
| 3 — UAE identity-service comparison | 6 / 5 | 6 / 5 | 3 passed | [Open report](uae_identity_live_pilot_02.md) |
| 4 — Lebanese identity-card preparation | 13 / 12 | 13 / 12 | 5 passed | [Open report](lb_identity_live_pilot_02.md) |

## Where the substantive answers are

- **Task 2:** open both saved guide revisions in each condition. The final chat response confirms storage and does not repeat the whole guide.
- **Task 3:** open each complete final Arabic answer.
- **Task 4:** open each saved checklist, manifest and original PDF attachments. The report provides correctly rooted archive links; model responses remain verbatim.

Each report also links every API input/output, exact frozen resources, pending evaluation and unfilled human-review template. The authored `reference_answer.md` is a private benchmark example, not a model answer.

## What the checks establish

The model chooses its own evidence ranges from the complete retained documents. Replay confirms authentic observations and verifies that citations point to lines observed before the associated claim or save. Egypt’s correction and preserved section, UAE’s read-only state and Lebanon’s actual exported files were also checked. Semantic support and substantive correctness remain separate human judgments.

A separate AI inspection found no apparent material procedural or citation-support error in the six outputs. Human review should particularly examine Egypt’s awkward translation clause and the relevance of Lebanon’s three additional conditional forms. These observations do not fill or replace the human templates.

## Experiment preservation

All three pairs used frozen commit `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1`, with 233 captured input files per episode. Saved pre-inference previews matched the sent initial requests. Strict input/artifact verification passed and pending evaluations reproduced. Every historical run remains unchanged.

The six episodes made **54 API requests** and used **680,229 provider-reported tokens**. No retries, model substitutions or post-inference source, budget or rubric changes occurred. Pricing was not verified, so no dollar cost is claimed.

There are now five distinct government tasks and twenty retained model episodes: ten matching current task methods and ten historical-method episodes. Task 5’s previously recorded response-length failures remain unchanged. No new tasks or benchmark admissions are implied. One fixed-order pair per task cannot estimate a language effect.

[Migration design and software validation](full_document_migration.md) · [Human-review navigation](human_review_guide.md) · [Structured batch result](complete_document_live_pilots.json).
