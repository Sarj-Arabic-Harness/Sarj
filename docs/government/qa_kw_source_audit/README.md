# Qatar and Kuwait source retry — 5 November 2026

**The published environment now reaches useful official sources in both countries.** This audit retained 14 detailed procedure cards and three distinct PDFs, alongside discovery pages and failed-response evidence. It does **not** add benchmark tasks: there are still 20 registered development packages, and human review remains pending.

The [audit record](audit.json) contains all 49 request observations, exact URLs, UTC capture times, content classifications, byte counts and SHA256 hashes. Identical bodies are stored once: 45 originals in total, including diagnostic responses. The four Kuwaiti procedure downloads all resolve to the **same** two-page application PDF; they are not four distinct forms. This is assistant research, not independent approval or a model experiment.

**Qualification follow-up:** the [Qatar school-premises investigation](../qa_school_qualification/README.md) identified the ministry's licensing portal but could not retrieve its instructions because of an upstream TLS error. The candidate is now on hold: unresolved wording, source completeness and complexity prevent admission. The original shortlist below records the initial research order; Kuwait transfer is the next lead, with its own gates still pending.

## What actually became accessible

| Location | Observed result | What it establishes |
| --- | --- | --- |
| [Qatar Sharek](https://www.sharek.gov.qa/) | Catalogs and ten detailed Arabic service cards retrieved | Real instructions for education premises, property, pension periods and government housing. |
| [Qatar Hukoomi](https://hukoomi.gov.qa/) | Homepage retrieved; categories include client-loading content | A discovery entrance; a loading shell is not procedure evidence. |
| [Qatar Interior, direct HTTPS path](https://portal.moi.gov.qa/wps/portal) | Actual homepage retrieved | The root URL's redirect to HTTP returned 503, while this HTTPS path worked. The forms index returned an HTTP 200 **request-rejected** page. |
| [Kuwait Interior procedures](https://www.moi.gov.kw/main/eservices/residence/services) | Four procedure cards and a common application PDF retrieved | Different requirements for transfer directions and first issue versus renewal. |
| [Kuwait central portal](https://e.gov.kw/) | HTTP 403 gateway response on root and Arabic homepage | No usable service content; the response identifies an Azure Application Gateway. Its underlying reason is not established. |
| [Kuwait municipality](https://www.baladia.gov.kw/) | HTTP 200 **request-rejected** page | No usable municipality procedure. HTTP status alone is insufficient. |
| Other inspected entrances | Qatar `www.gov.qa` and Kuwait PACI returned 503; Kuwait passport entrance returned a 307 response; residency e-form returned a login page | These responses supply no public application workflow. No login or form submission was attempted. |

The earlier [4 November audit](../expansion_research/README.md) recorded cloud CONNECT denials. The new enforced allowlist includes `*.gov.qa`, `gov.qa` and `*.gov.kw`. These later results replace that access blocker for the sources successfully retrieved; they do not imply that every service or linked host is available.

## Selection decisions

These six entries are **research candidates**, not six admitted tasks or a promised batch. Different sources, tool languages or direction variants do not automatically become independent benchmark items.

| Priority / candidate | Actual evidence and prospective work | What still prevents task admission |
| --- | --- | --- |
| **1. Qatar private-school premises** | [Expansion](documents/qa_school_1.txt), [land annexation](documents/qa_school_2.txt), [building annexation](documents/qa_school_3.txt). Compare branches, distinguish documents at submission from documents during processing, and prepare a dependency artifact with supported citations. | No underlying request template, plans, inspection report or approvals retained. Clarify source inconsistencies and verify sufficient operational depth before calling it a complex task. |
| **2. Kuwait sponsorship transfer** | [Government → private](documents/kw_transfer17_18.txt), [private → government](documents/kw_transfer18_17.txt), [actual common form](evidence/kw_transfer17_18_pdf.pdf). Different permissions, letters and work-permit requirements support direction-sensitive preparation and form-field mapping. | Cards are undated; the linked regulation is from 2019. Current applicability and field behavior need verification. No applicant/sponsor data or approvals exist in these resources. |
| Reserve: Qatar property registration | [First registration](documents/qa_property_register.txt) and [plan issuance](documents/qa_property_plan.txt) support comparing eligibility and document requirements. | Do not assume plan issuance is an available prerequisite for an unregistered property: it lists a title-deed copy. The referenced fee-exemption decision is not retained; no property dossier is supplied. |
| Reserve: Qatar pension-period purchase | [Unpaid leave](documents/qa_pension_leave.txt) and [notional service](documents/qa_pension_service.txt) distinguish employment status, eligibility and payment conditions. | No authentic salary/service/date case or official worked example. A percentage alone does not establish a complete numerical task. |
| Reserve, related lineage: Kuwait family residence | [First issue](documents/kw_family_first.txt) and [renewal](documents/kw_family_renewal.txt) differ in document and age-related conditions. | Same authority and common form as the transfer candidate. Check procedure/outcome independence, currentness and legitimate case inputs before counting another task. |
| Hold: Qatar government housing | [Handover](documents/qa_housing_handover.txt), [extension](documents/qa_housing_extension.txt) and [maintenance](documents/qa_housing_maintenance.txt). | Handover and extension show dashes for requirements; those are not proof of no requirements. Maintenance supplies a small checklist. No sufficiently documented complex workflow or case is established. |

### Why the school candidate comes first

The three cards, displayed as published on **30 January 2025**, document genuinely different operations. The expansion card asks for building plans and an expansion letter. The annexation cards distinguish an initial request from later inspection and approval documents; the building card additionally lists a civil-defence certificate. This provides a concrete basis for branch selection and staged preparation, rather than adding tool calls to a simple lookup.

The cards label the service free but separately state a **conditional QAR 3,000 renewal charge** when the referenced license has expired. This must not become an unconditional service fee. The land card's title and document list refer to land, but its purpose says adding a building. Both annexation cards also use the term `الرخصة المرورية`; its intended meaning and the license referred to in the renewal condition are unresolved. Preserve the wording, seek corroborating authority instructions and do not silently correct it from intuition.

These observations justify further qualification, not automatic admission. A small comparison table alone may still be too easy for the complex core. Before construction, obtain the underlying ministry resources or establish a fully specified, source-scoped artifact with enough consequential dependencies. Keep a fixed authentic corpus and complete-document access: no answer-bearing passage menu.

### What the Kuwaiti form contributes

The [two-page original](evidence/kw_transfer17_18_pdf.pdf) has 47 PDF widgets on page 1 and 40 on page 2. The assistant inspected [page 1](renders/kw_residence_form_page1.png) and [page 2](renders/kw_residence_form_page2.png): applicant/resident details, employer/sponsor details, declarations, signatures/seals, transferor details, accompanying persons and official-use sections are present. Widget counts do not establish that every field can or should be completed. No fields were filled and no embedded scripts were executed.

The form contains no actual applicant case. It can support a preparation/field-mapping artifact after extraction review, but cannot yet support a fully completed application or an applicant-dossier audit. Preserve signatures, seals and official-use areas. Filling those from invented data would violate the benchmark's input-provenance rule.

The [linked residency regulation](evidence/kw_residence_regulations.pdf) identifies Ministerial Decision 957 of 2019 and a Kuwait Alyawm supplement dated 21 October 2019. Being linked from today's portal does not establish that it is the current consolidated law. The common form's PDF metadata reports creation in 2017 and modification in 2019; metadata is not a legal effective date. A current-service task needs currentness verification; a historical/source-scoped task must state its actual scope without pretending to establish today's legal position.

## Evidence and extraction boundaries

- `evidence/`: complete original response bytes for actual official pages/PDFs, including discovery material. `responses/`: retained error, rejection, redirect and login bodies, excluded from procedure evidence.
- `documents/`: all static HTML body text in DOM order after removing script/style/noscript nodes; navigation is retained. This does not execute the client application or certify a browser-rendered full service. PDF text is native extraction for every page; Arabic reading order, tables and form fields still need verification.
- `renders/`: the two inspected common-form pages. The separate [civil-defence PDF](evidence/kw_civil_guidelines.pdf) has six pages and **zero native text**; no transcript or content-based candidate was invented for it.
- `audit.json`: each observation links the original and any derived text/renders by path, length and hash. Its candidate IDs are research labels, not `GOV-…` task IDs. Source dates and capture dates are distinct. Public access does not resolve reuse permissions or human review.

The complete captures preserve uncertainty and conflicting text. These research extracts are not an approved runtime corpus, gold answer or citation selector. Task admission still requires full resources, a solvable outcome, input provenance, independent evaluation criteria, AR/EN interface equivalence, controls and human review. No model API calls were made during this retry.

## Next construction step

The **Qatar school-premises qualification is complete for the currently accessible evidence**; its [hold decision and reopening requirements](../qa_school_qualification/README.md) preserve the unresolved gaps. Continue **Kuwait transfer/currentness and form-field verification** as the next lead. If it also lacks sufficient evidence or complexity, keep it as a reserve and investigate the next candidate; do not create a task to satisfy a country quota. The remaining 20-task human-review backlog stays visible in the [review guide](../human_review_guide.md).
