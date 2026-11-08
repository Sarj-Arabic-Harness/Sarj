# Qatar school-premises candidate: qualification result

**Reopened on2026-11-08:** [Task21 is implemented](../../../domains/government/scenarios/qa_school_premises_dossier_audit/README.md) as a bounded inventory/preparation audit using complete retained service cards and explicitly fictional cases. [Fresh probes](reopened_access.json) still show ministry/legal-portal failures. The package does not claim a complete licensing workflow. Earlier deferral instructions and20-task counts below are historical, not current status.

**Current status (2026-11-06): Task 21 is deferred at the user’s request. Continue with [Tasks 22–30](../batch03.md); the access findings below remain historical evidence.**

**Active focus: resolve Task 21 before moving to any other candidate.** The user reserved number 21 for Qatar private-school expansion and annexation preparation. It is not yet registered. The [latest access check](post_publication_access.md) confirms that the environment update is applied, but cloud requests still receive website security blocks/TLS errors. Both portals open in the user's browser; actual public document links/originals are the next input. The [retained Commerce manual](resolution_attempt_01.md) adds evidence but does not resolve the Education questions.

The initial qualification below found insufficient evidence to register the candidate. Its original observations remain preserved; the earlier recommendation to move to Kuwait is superseded by the user's instruction to stay on Task 21.

This records the initial source-qualification investigation after the [Qatar/Kuwait shortlist](../qa_kw_source_audit/README.md), now followed by active resolution work. It is assistant research, not human approval. The benchmark still has **20 registered development packages**. No task/runtime/rubric was changed, no model API call was made, and no official application was submitted.

## What the follow-up established

| Evidence inspected | Actual result | Use in the qualification decision |
| --- | --- | --- |
| [Ministry Maaref portal](https://eduservices.edu.gov.qa/) — [retained page](evidence/education_services.html) | Public homepage retrieved. | Establishes a ministry service-discovery route. |
| [Public service catalog](evidence/education_public_catalog_api.json) | Contains `تراخيص المدارس الخاصة`, with the explicit destination `https://edulicenses.edu.gov.qa/home/PrivateSchools`. | Establishes the licensing entrance independently of a guessed hostname. It does not supply licensing rules. |
| [Private-school licensing portal](https://edulicenses.edu.gov.qa/home/PrivateSchools) | HTTP 503 with an upstream `CERTIFICATE_VERIFY_FAILED` message. | No instructions, forms or attachments obtained. TLS verification remained enabled. |
| [Main ministry site](https://www.edu.gov.qa/) | Root, robots and sitemap attempts returned the same TLS error; the apex hostname also failed. | These attempts do not establish that the site is unavailable in the user's browser or permanently down. |
| [Ministry private-school FAQ](https://eduservices.edu.gov.qa/FAQ/Pso.aspx) — [complete static text](documents/education_private_faq.txt) | Student admissions, transfers, age/grade placement and related records. | Relevant to a different procedure; it does not resolve premises licensing. No requirements were transferred between the procedures. |
| [Sharek ministry category](documents/sharek_education_all.txt) | Repeats the same three premises service cards. | Same source lineage, not independent corroboration of disputed wording. |
| [Al Meezan entry point](https://www.almeezan.qa/) | Proxy CONNECT 403; this hostname is outside the current allowlist. | No legal content retrieved or relied on. This is a different failure from the ministry's upstream TLS errors. |

The catalog was discovered from the public homepage's menu scripts and configuration. A first request used the service base and returned an empty 404; the configuration specifies a separate API base, and the corrected public GET succeeded. All attempts are retained in [audit.json](audit.json). No login, applicant query, client-script execution or write request was used. Discovery code is archived as evidence, not imported into the benchmark runtime.

## What remains unresolved

| Question | Existing evidence | Why it matters for evaluation |
| --- | --- | --- |
| Does the land-annexation description actually mean land or a building? | The [land card](../qa_kw_source_audit/documents/qa_school_2.txt) has a land title and document list, but its purpose says adding a building. | A grader cannot require one repaired interpretation without authority evidence. Preserve the contradiction. |
| What is meant by `الرخصة المرورية`, and which license does the renewal condition refer to? | The [land](../qa_kw_source_audit/documents/qa_school_2.txt) and [building](../qa_kw_source_audit/documents/qa_school_3.txt) cards contain the wording. | Do not substitute a guessed school, building or traffic license in the expected answer. |
| Is QAR 3,000 an unconditional annexation fee? | The cards label the service free and separately state a charge under an expired-license renewal condition. | The captured wording supports a conditional distinction; it does not establish the underlying fee instrument, every related charge or current legal effect. |
| What is the full operational sequence and application contract? | The cards distinguish submission documents from later documents. Underlying ministry instructions, templates and attachment rules were not retrieved. | A short list of stages cannot justify an invented approval sequence, mandatory tool path or complete application. |
| Do we have an institution/applicant case? | No legitimate dossier, building plans, inspection report or approvals are supplied. | A completed-form or dossier-review task would lack essential inputs. Do not fabricate them. |

The three existing cards remain accessible in full: [expansion](../qa_kw_source_audit/documents/qa_school_1.txt), [land annexation](../qa_kw_source_audit/documents/qa_school_2.txt) and [building annexation](../qa_kw_source_audit/documents/qa_school_3.txt). Their displayed publication date is 30 January 2025; it is not a verified legal effective date. The original HTML and hashes remain in the [earlier audit](../qa_kw_source_audit/audit.json), without recapture or duplicated originals here.

## Why this does not become a complex task yet

A bounded comparison of those three cards is possible. It could assess faithful reporting of document lists and explicit uncertainty. That is different from demonstrating a complete licensing-preparation workflow. The available evidence does not yet establish enough consequential dependencies or conditional form fields for the intended complex core.

Adding file saves, scheduled corrections or extra tool calls would not repair that weakness. Nor should a model be penalized for failing to infer an undocumented procedure or resolve an official contradiction. The [structured gate assessment](audit.json) therefore records source completeness, operational ambiguity, complexity and form-input gaps separately. A pending gate is not a model failure or a human rejection.

To reopen this candidate:

1. Retain the underlying official licensing instructions and forms from the identified portal or another corroborated official publication.
2. Resolve the disputed wording with authority evidence, or define a bounded alternative with an unambiguous substantive outcome that needs no guess.
3. Map a meaningful dependency/conditional-field problem and private success criteria; demonstrate solvability from the complete agent-visible resources.
4. For form filling or dossier review, supply legitimate case inputs and preserve signatures/official-use sections. A blank template alone is insufficient.
5. Record source/version scope and complete the required human source, Arabic and interface reviews before admission.

**Sequencing constraint:** remain on Task 21 until its source and design issues are resolved. Kuwait sponsorship transfer and all later candidates remain deferred.

## Saved evidence and checks

[audit.json](audit.json) records 16 read-only requests, 15 obtained response bodies and 11 distinct byte-preserved originals. Identical TLS error responses share one file; the CONNECT denial has error metadata and no invented body. No new official PDF or application form was retrieved.

- [Original pages, public catalog and discovery files](evidence/README.md).
- [Complete static text and extracted links](documents/README.md).
- [Diagnostic response bodies](responses/README.md), excluded from procedure evidence.

Each original and derived artifact is SHA256-bound. Capture timestamps are explicitly UTC. Extraction is research material and remains subject to review; access and hashes alone do not establish source-use rights, correctness or current applicability. The initial investigation made no network change; the resolution follow-up saved a limited draft, and the [post-publication check](post_publication_access.md) confirms its application with the remaining website-access limitations.
