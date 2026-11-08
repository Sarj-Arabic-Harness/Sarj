# Tasks91–100: final construction batch

**Completion update — 2026-11-08:** Task 21 is now registered and Task 30’s Arabic API follow-up has completed. The current collection has 100 executable development tasks. See the [completion audit](completion_audit.md). The batch-time counts and deferred status below are retained as historical context.

The later [user-requested reruns](batch10_failed_reruns.md) provide current review navigation. Original construction pilots and their evaluations remain separately retained.

Task90 is preserved. This batch adds ten development tasks, bringing the executable registry to **99 tasks numbered through100**. Task21 remains unregistered at the user's request; Task30's Arabic live-validation follow-up remains separately deferred. No task is admitted as an independently reviewed benchmark item merely because construction or an automatic check passes.

## Selection and demands

| Task | Country | Actual work required | Main artifacts |
|---|---|---|---|
|91|Kuwait|Inspect a defective fictional residence PDF and separate facts; repair swapped applicant/sponsor IDs, stale email and dates; apply a later passport correction.|Corrected original PDF and evidence-based review|
|92|Jordan|Discover/download the identity form through the retained official library; compare an actual fictional draft with bilingual names and address facts; repair and update it.|Corrected identity PDF and discrepancy review|
|93|Jordan|Clarify request type and spouse identity; complete conditional fields on the Gaza-resident card form; revise household contact data.|Unsigned card application and review|
|94|Egypt|Reconcile company, representative, agreement scope and two bilingual signers across two different official originals.|Unsigned declaration and signers statement, with evidence gaps|
|95|Egypt|Inspect native browser controls, clarify applicant role, fill company/contact/branch/accreditation fields, and preserve missing-upload blockers.|Actual inert HTML and field JSON, with readiness review|
|96|Lebanon|Triage three foreign-birth cases by location, elapsed year and parent status; correct a date that changes the judicial route; recover the latest case in a fresh session.|Structured case register and dependent action plans|
|97|Qatar|Reconcile an original capital-change form, unsigned manager letter and shareholder arithmetic; reverse an increase into a reduction while preserving ownership ratios.|PDF, letter, shareholder CSV and numerical JSON|
|98|Saudi Arabia|Read separate actual/forecast ledgers, select rolling windows, exclude non-supply financing and an old entry; revise registration conclusions after a forecast correction.|Audit CSV, calculation JSON and source-based explanation|
|99|Saudi Arabia|Join product/volume files, classify sugar-band boundaries, calculate ready-to-drink dilution and excise, distinguish exclusions/zero rates/missing energy price, and reconcile printed unit inconsistencies.|Calculation JSON and evidence-based review|
|100|Qatar|Clarify and select the consulting-licence route from two authentic originals; complete bilingual branch fields; replace the representative and recover that change after a real session reset.|Unsigned two-page PDF, identity register and documentary handoff|

Six tasks require actual PDF drafts (91–94,97,100); two include received-draft repair (91–92). Browser tasks92/95 exercise real Chromium over retained originals. Tasks96/100 have genuinely separate API conversations with persisted files; four tasks93/95/96/100 require a finite clarification. Tasks97–99 require cross-file or multi-artifact arithmetic. All ten have an explicit later case correction. These are implemented demands, not a claim that every item meets an independently reviewed complexity threshold.

## Inputs and authenticity

Every official claim comes from retained government originals and complete mechanically addressed source text. `source_manifest.json` records URLs, timestamps, hashes, extraction method and limitations; `source_lock.json` binds the material. The model selects its own source pages, lines and justification. No private reference or curated evidence menu is supplied.

The user's explicit permission covers **clearly labelled fictional applicant data**, while official materials remain authentic. Each task therefore has a separate `case_files.json` registry and actual read-only files under `case_files/`. Drafts in91/92 are generated over authentic blank forms but labelled fictional; they are received case inputs, not previous model outputs or genuine applications. No supporting ID, certificate, signature, approval or unavailable government response is fabricated.

The Kuwait residence form and Lebanon foreign-events procedure share earlier source/procedure lineages. They add new case/interaction demands and must not be counted as independent procedural families. The Saudi beverage guide's examples contain printed unit inconsistencies; the retained extraction preserves them. A capture date does not establish effective law, and narrated applicant facts do not prove eligibility or document authenticity.

## Runtime and tool boundaries

The opt-in `case_files_workspace` profile extends the existing local case workspace. `list_case_files`, `read_case_file` and, where needed, `inspect_case_pdf` read only registered, hash-bound fictional inputs. They cannot read arbitrary repository paths or private expected answers. `calculate`, offered only for97–99, implements bounded decimal arithmetic without code execution or financial interpretation.

For scanned or difficult native-text forms92/93/94/100, `inspect_source_layout` exposes **all** mechanically recognized words and bounding boxes on every retained original PDF page, including unrelated sections. It is OCR geometry, not vision, a private field map or a citation whitelist. Complete source text supplies page/line citation addresses. Source and transcription/OCR limitations remain visible and independently reviewable.

Native drawing segments are paginated in their original order, with total/next offsets; all page text and widgets remain visible and every drawing segment remains accessible. This prevents dense vector forms from forcing oversized tool observations, without selecting answer fields or changing the native request-size guard.

Native PDF checkboxes and radio buttons are supported only by the new profile; older profiles keep their previous behavior. Originals remain prefixes of the incremental draft bytes, and official-only fields, signatures and unrelated controls are protected by private checks. Browser forms are actual local DOM controls, with no scripts, upload simulation or government backend. A required missing upload in95 remains a blocker; exporting a local draft is not submission.

AR/EN conditions keep user messages, source/case files, identifiers, schema structure, limits, finite corrections and grading fixed. Only tool/error descriptive language changes. The primary user request and output prose remain Arabic. Initial limits are90agent steps,80tool calls,1800seconds and40000characters per message; the complete API request retains the existing500000-byte transport guard. These are recorded trial constraints, not undisclosed changes to other domains.

## Evaluation and review

Each package contains the public task and tools, source/case provenance, private reference artifacts, expected structures, semantic criteria and evaluation protocol. Deterministic evaluation replays actual tool calls, binds exported bytes, checks source-citation addresses, verifies required file inspection, checks first/latest transfers and numerical outputs, and tests actual session isolation where required.

Meaning, source entailment, Arabic quality, legal scope, visual readability, completeness of the action plan, tool-language equivalence, rights and benchmark admission require independent review. A clean automatic result is not a legal or semantic pass. A model failure does not establish a defective task.

Review the run-specific frozen inputs and literal model outputs; authored `reference_bundle.json` is a software control, never an API answer. All initial pilots and bounded repeats must be retained. See [live pilot report](batch10_live_pilot.md), [task index](tasks.md) and [research records](batch10_research/README.md).
