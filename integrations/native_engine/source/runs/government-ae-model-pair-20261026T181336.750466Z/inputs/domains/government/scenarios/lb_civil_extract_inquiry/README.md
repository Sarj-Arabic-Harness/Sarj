# Lebanon electronic individual civil-extract inquiry

`GOV-GI-LB-001-ar` revision **2.0** is an executable **development draft**, adapted from actual DGCS documents. It asks, in Arabic, how first and later electronic individual civil-extract issuance work for applications within Lebanon, what happens after a record change, where the real request form is, and the fees and processing time according to the available sources. It is an information request, with no applicant record or submission.

Technical execution and source traceability can be validated locally. Independent administrative, Arabic and PDF-transcription review remain pending; registration is not release admission or confirmation of current law. Related future translations and variants belong to leakage group `LB-DGCS-ELECTRONIC-INDIVIDUAL-EXTRACT`, kept together when assigning splits. This public, iteratively developed item stays in `dev`.

| File | Purpose and visibility |
| --- | --- |
| [task.json](task.json) | Request, scope, limits, tool bindings and private scoring specification. Only its public projection reaches the model. |
| [policy.md](policy.md) | Short shared Arabic instruction (legacy filename); no government policy or solution outline. |
| [tools.json](tools.json), [tools.ar.json](tools.ar.json), [tools.py](tools.py) | Equivalent English/Arabic public contracts and shared local read-only handlers. |
| [conditions.json](conditions.json), [conditions.py](conditions.py) | Matched tool-documentation/error languages, condition hashes and trusted selection. Same task and evidence in both conditions. |
| [db.json](db.json) | Four source records and 11 attributed passages; content is revealed through tools, not included wholesale in the initial prompt. This is a source collection, not citizen data. |
| [source_notes.json](source_notes.json) | Private passage locators, extraction provenance and hashes. Original PDF/HTML files remain in the [capture directory](../../sources/evidence/dgcs_20261025/README.md). |
| [reference.json](reference.json), [reference_answer.md](reference_answer.md) | Private A1–A8 content criteria and an Arabic reference answer with citations. Equivalent correct answers are accepted. |
| [checks.py](checks.py) | Deterministic evidence-observation, citation-reference and unchanged-state checks. |
| [evaluation_protocol.md](evaluation_protocol.md) | How to review a run, calculate results and interpret limitations. |

The tools verify retained original bytes before returning metadata/passages. Missing or corrupt evidence produces an infrastructure error; there is no generated substitute or live fallback. Passages are curated excerpts of real resources. The PDF Arabic was visually transcribed after automated extraction proved unreliable; hashes establish preservation, not transcription accuracy. A human must still compare those passages with the originals.

The actual source set is the [electronic page](https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic), [leaflet](https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/Leaflet.pdf), [blank form](https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf), and the individual-extract section of the [civil-office page](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4). Original captures are dated 25 October 2026. Their publication/effective dates are unknown; no current tariff is assumed.

Run `python3 scripts/run_government_software.py` from the repository root for the same eleven authored evaluator cases in each language condition (22 case-condition checks). See the [language-condition design](../../../../docs/government/tool_language_conditions.md), [execution diagram](../../../../docs/government/task1_execution.md) and [optional API guide](../../../../docs/government/model_api.md). Local checks do not call a model or supply independent human grades. Arabic is the primary tool-interface condition; the API command requires explicit `--tool-language ar|en`. The shared instruction and execution limits are Arabic in both conditions; there is no additional task context. Original source passages stay unchanged. Independent bilingual-equivalence review remains pending.

Revision 2 removes the previous document-reading prescription, fee-interpretation hints and English prompt wrapper. Evidence integrity accepts any authentic source-reading path; private correctness and source-support review determine whether it is sufficient. Validated alternatives can omit either the introductory page or the blank form. See the [revision rationale and exact prompt](../../../../docs/government/task1_revision_2.md). Historical guided-v1 API runs remain preserved and do not test revision 2.
