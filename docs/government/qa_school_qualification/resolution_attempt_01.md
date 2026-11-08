# Task 21: active source-resolution work

**Reopened on2026-11-08:** [Task21 is implemented](../../../domains/government/scenarios/qa_school_premises_dossier_audit/README.md) as a bounded inventory/preparation audit using complete retained service cards and explicitly fictional cases. [Fresh probes](reopened_access.json) still show ministry/legal-portal failures. The package does not claim a complete licensing workflow. Earlier deferral instructions and20-task counts below are historical, not current status.

**Later update:** the saved network additions have been published and are enforced. The [post-publication check](post_publication_access.md) records continuing website security/TLS failures and the next source-collection step. The draft status below is the historical result from this resolution attempt, not a request to publish the same settings again.

**Task 21 remains the active candidate: Qatar private-school expansion and annexation preparation.** The user instructed us to resolve it before moving to Kuwait or any later task. Number 21 is reserved; there are still 20 registered executable development packages. Task 21 is not yet registered, implemented or admission-reviewed.

This follow-up makes substantive sourcing progress: the [Commerce Ministry's complete 56-page procedures manual](evidence/commerce_procedures_manual.pdf) is retained, with [native text for every page](documents/commerce_procedures_manual.txt). It does not yet resolve the Education procedure. The [capture record](resolution_attempt_01.json) preserves all nine requests, originals, derivatives, limitations and the saved network-draft result.

## New evidence and what it changes

| Resource | Verified observation | Consequence for Task 21 |
| --- | --- | --- |
| [Commerce procedures manual, page 16](renders/commerce_manual_page16.png) | The service-villa procedure expressly lists `موافقة المرور` alongside civil-defence and activity-dependent external approvals. The permitted-activity list includes kindergartens. It also distinguishes administrative/commercial villas. | Traffic approval is a real documented requirement in a related premises context. Do **not** dismiss Sharek's `الرخصة المرورية` as a typo. However, the two terms have not been shown to mean the same document, and the villa procedure must not be generalized to every private school. |
| Manual pages 15, 38 and 48 | Separate commercial-license issuance, location-change and renewal requirements, including conditional documents. | These can contribute substantive planning material only after establishing their applicability. School annexation is not automatically a commercial-license location change. |
| Manual pages 54–55 | An under-construction license is distinguished from permission to operate, with staged completion. | A potentially meaningful dependency is documented; it is not permission to invent an Education approval sequence or assume that this route applies to the candidate. |
| [Law-labelled ministry download](evidence/commerce_premises_law.pdf) — [page render](renders/commerce_law_page1.png) | The downloaded PDF contains only one page: the preamble and Article 1 definitions of Law 5/2015. | It is an excerpt, not the complete law or its amendments. Missing articles, school rules and fee provisions cannot be reconstructed from it. |
| [Commerce Ministry investor page](https://www.moci.gov.qa/local-investor) — [retained text](documents/commerce_local_investor.txt) | Links the actual manual, the law excerpt and the Al Meezan legal portal. | Supplies official discovery provenance. Upload-folder dates are not effective dates or proof of current applicability. |

The assistant visually inspected manual page 16 and the law excerpt. Other manual text was read selectively for research, while **all 56 pages** remain available in the retained original and native extract. Native Arabic extraction and the manual's applicability still need review. PDF metadata reports creation in 2023; the hosting URL contains `2026-06`. Neither establishes the governing date of every procedure.

## Questions still open

1. The land-annexation card's title/document list versus its building-purpose wording.
2. The exact school-annexation traffic document, including whether it is the same approval described for service villas.
3. The authority and applicability of the conditional QAR 3,000 renewal charge.
4. The full Education instructions, templates, attachment requirements and evidenced relationship to Commerce procedures.
5. Legitimate institution/case inputs if the final task involves completing a form or reviewing a dossier.

These are separate questions. Finding a related traffic approval addresses one mistaken assumption; it does not close all source gaps. The candidate's complexity assessment also remains open: the new manual adds material, but its verified relationship to the school procedure must drive the task, not an artificial increase in documents or calls.

## Access diagnosis and prepared action

The licensing endpoint still returns an upstream TLS `CERTIFICATE_VERIFY_FAILED` response:

`https://edulicenses.edu.gov.qa/home/PrivateSchools`

The main Education site and the Single Window investor site returned the same class of error. A read-only HTTP entry test for the licensing portal redirected to HTTPS and failed there too. No TLS verification was disabled, no proxy was bypassed, and no login or form submission was attempted. This does not establish that the user's browser will fail identically.

The Al Meezan legal portal has a **different** blocker: its hostname is outside the current network allowlist. A confirmed configuration draft adds only:

- `almeezan.qa`
- `www.almeezan.qa`

All 49 previous custom destinations and the other configuration fields were preserved. The tool returned `status: saved` and `requires_publish: true`. This records a saved draft, **not applied connectivity**. The user must review/save it in environment settings and publish the environment. It neither repairs the ministry's upstream certificate problem nor guarantees that Al Meezan will supply every missing instruction.

## Continuation after publication

Stay on Task 21. Verify that the legal portal can actually be retrieved, locate the authoritative private-school licensing and fee instruments, and compare their complete texts with the retained service cards and Commerce manual. Preserve any unresolved discrepancy; do not silently choose a preferred interpretation.

Then finalize the solvable public request, complete resource corpus and private evaluation criteria under the existing construction authorization. Any remaining case-data requirement must be sourced legitimately. Registration and API testing require the corresponding executable package; this report does not establish one. Stay on Task 21, and keep human review pending until actual judgments are recorded.
