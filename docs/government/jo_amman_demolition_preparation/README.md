# Amman demolition permit — source audit and implementation status

**Current status, 4 November 2026: Task 7 is executable and its Arabic/English API pair is retained.** The user directed finishing Amman before moving on. The implemented task creates a generic preparation guide and actual local reference packet with both official PDFs. It preserves unknown document stages; it does not execute municipal approvals. See the [task package](../../../domains/government/scenarios/jo_amman_demolition_preparation/README.md), [validation](../amman_preparation_validation.md) and [actual saved model outputs](../amman_preparation_live_pilot_01.md). Both episodes finished, with a known citation-format checker failure recorded; human review remains pending.

**The remainder of this page records the historical 3 November source audit and initial selection hold.** That hold was a coverage-selection judgment, not a technical inability to implement this bounded task. Its source findings and original evidence remain unchanged. Reusing Task 4’s import-to-packet dependency adds a distinct municipal procedure, not a new independent memory or workflow-execution capability.

## What was checked

On 3 November 2026, the official catalogue and both linked PDFs were downloaded again. Both PDFs are **byte-identical** to the retained 25 October captures. All **three service-card pages and seven manual pages** were visually inspected. The current catalogue still binds this service to the same two PDFs.

| Official resource | Retained evidence | Finding |
| --- | --- | --- |
| [Service catalogue](https://www.ammancity.gov.jo/ar/gameservices/eservices.aspx) | [Actual HTML](../../../runs/government-amman-source-audit-20261103T213044.496642Z/amman_catalogue.html) · [Service/link association](../../../runs/government-amman-source-audit-20261103T213044.496642Z/catalogue_service_links.json) | Names the owner-request demolition service and links the card/manual. |
| [Service card](https://www.ammancity.gov.jo/ar/gameservices/docs/daleeldepts/95.pdf?23332) | [Original PDF](../../../runs/government-amman-source-audit-20261103T213044.496642Z/amman_demolition_card.pdf) | Three pages; **14 required-document rows**, seven on page 1 and seven on page 2; issuer and format associations; conditional procedure on pages 2–3. |
| [User manual](https://www.ammancity.gov.jo/ar/gameservices/usermanual/157.pdf?23332) | [Original PDF](../../../runs/government-amman-source-audit-20261103T213044.496642Z/amman_demolition_manual.pdf) | Seven pages; historical initial upload, submission and inquiry illustrations. |

The catalogue-listed application and inquiry endpoints were also fetched without supplying any applicant data. Both redirected to an official error page whose final HTTP status was 200. Their [exact responses and redirects](../../../runs/government-amman-source-audit-20261103T213044.496642Z/retrieval_followup.json) are preserved. They provide no additional procedural evidence. This does not establish a general website outage or failure of every navigation path. No form was submitted, and no application status was queried.

## What the documents establish—and leave unresolved

The card describes a service within Greater Amman boundaries, requested by the owner. Its fourteen rows preserve distinct documents, issuers and formats. After preliminary approval it describes additional documents and an electronic-payment reference for the deposit; rejection requires correction and reinspection. A submission receipt is not the permit or proof of approval.

Manual page 6 displays four named initial-upload categories—owner authorization, identity-document image, engineering plan and registration deed—plus “other attachments.” This is a historical screen, not a complete current requirements list. **Neither document assigns every required item to an individual stage.** An item absent from that screenshot cannot automatically be labelled “after approval,” and “other attachments” proves no particular missing form.

The card's PDF metadata is dated July 2024 and the manual's November 2021. These metadata dates, the fresh download and the catalogue link do not establish effective dates, current precedence or present application behavior. The card's published 6,000-dinar amount is described as a deposit; it is not evidence of a complete current tariff. The two five-working-day requirements, thirty-day correction wording and thirty-day standard service time must remain distinct. No actual trigger date or calendar is supplied for calculating due dates.

The [private evidence map](../../../runs/government-amman-source-audit-20261103T213044.496642Z/ai_source_inspection.json) preserves all fourteen rows and page-specific findings. It also flags literal wording such as the contractor row's `عملية الحفر`; the audit does not silently rewrite it. The [ten full-page renders](../../../runs/government-amman-source-audit-20261103T213044.496642Z/page_images/) and two detail crops are deterministic views of the original PDFs. Selected AI transcriptions require human verification and are **not** a complete model-facing corpus or a citation menu for an evaluated model.

## Historical rationale for holding the stronger task

A truthful guide can leave the missing stage assignments explicit. That is a solvable, bounded inquiry. The gap becomes a task defect only if the reference demands unsupported assignments.

For the proposed workflow, saving a prose stage map does not demonstrate executing its branches. Importing the card and manual into a local packet is a real file dependency, but it repeats Task 4's narrow assembly mechanism. It does not establish new planning, memory, recovery or cross-authority execution coverage. No actual applicant documents, blank application forms or observed municipal state were obtained; this is a limit of the available design, not a rule that every preparation task requires personal data or a blank form.

The decision is therefore to retain the source-backed candidate and conditional design, while holding executable F03 selection. It follows the [necessary-complexity and solvability criteria](../task_selection_protocol.md), together with the user's preference for carefully selected complex tasks and authentic resources. It is not a claim that the service is invalid or that every Amman-based task would be unsuitable.

## Historical conditional design and proposed gate

The [conditional design](conditional_design.md) contains an example Arabic request, proposed tools and saved outputs, private checks, meaningful controls, prospective budgets and reuse attribution. It is an authored design sketch, not an official application or an implemented task. It retains full-document/model-selected citations as a requirement for any later implementation.

Continue on `government-domain`. This audit belongs in `docs/government/jo_amman_demolition_preparation/`; original retrievals and page renders are in the linked `runs/` archive. No scenario was added under `domains/government/scenarios/`, no runtime or shared budget changed, and no API pair was run. Existing source and run history is preserved.

Promotion requires a substantive source-supported dependency with an inspectable outcome and a failure case beyond producing an unsupported summary or adding more calls. Complete stage-specific preparation additionally needs authoritative stage assignments or legitimate case materials. If those cannot be obtained, retain the narrower guide candidate and examine another municipal reserve—currently Saudi restoration-permit preparation—without assuming it will qualify.

**Human source, Arabic and task review remains pending.** This audit assigns no human ratings or benchmark admission. [Machine-readable audit](source_audit.json) · [Original retrieval records](../../../runs/government-amman-source-audit-20261103T213044.496642Z/retrieval.json) · [Independent methodology analysis](conditional_design.md).
