# Lebanon electronic individual civil-extract inquiry

**Task 1** (`GOV-GI-LB-001-ar`) is an executable **development draft** using four actual retained DGCS documents. The unchanged Arabic question asks about first and later issuance within Lebanon, changed records, the official blank form, fees and processing time. No applicant record or transaction is needed.

The model now chooses its answer and its evidence from the **complete retained text**, rather than selected answer passages. Both HTML bodies include navigation and all services; all five PDF pages have readable-text transcriptions. The corpus contains four documents, seven addressable pages and 557 lines. PDF image/unreadable-region limitations are recorded separately; linked media are not silently fetched or invented. Original captures remain unchanged.

| Component | Purpose and visibility |
| --- | --- |
| [task.json](task.json), [policy.md](policy.md) | Natural Arabic question, neutral citation instruction, execution limits; grading fields stay private. |
| [tools.json](tools.json), [tools.ar.json](tools.ar.json), [tools.py](tools.py) | Equivalent English/Arabic documentation for `list_documents`, `search_documents`, `read_document`. |
| [conditions.json](conditions.json), [conditions.py](conditions.py) | Fixed condition selection and trusted localized errors; same source text and execution in both conditions. |
| [db.json](db.json) | Four document IDs only; no curated passage list or citizen database. |
| [full_sources.json](full_sources.json), [full_corpus.py](full_corpus.py) | Complete addressable text, provenance and integrity verification. Tools reveal only requested observations. |
| [build_full_corpus.py](build_full_corpus.py), [documents/](documents/) | Generic reproducible extraction, full PDF transcripts, all rendered PDF pages and coverage limitations. |
| [source_notes.json](source_notes.json) | Private provenance and scope review. [Original captures](../../sources/evidence/dgcs_20261025/README.md) retain their actual bytes. |
| [reference.json](reference.json), [reference_answer.md](reference_answer.md) | Private A1–A8 criteria and one example answer. Its evidence spans are examples, not allowed-reference lists. |
| [checks.py](checks.py), [evaluation_protocol.md](evaluation_protocol.md) | Authentic observation/citation checks and human semantic review protocol. |

A citation looks like `[DGCS-LEAFLET-20261025#p2:L3-L8]`. These addresses are mechanically assigned to the complete text. The model chooses the range; it may cite any real range it has observed through search or read. Automatic checks establish existence and prior observation, while human review assesses relevance, entailment and completeness. Correct-looking addresses alone do not establish a correct answer.

Search scans all lines in fixed overlapping windows, with deterministic ordering and pagination; it has no answer labels or reference-answer ranking. Reads allow any page and line range. Missing/corrupt resources cause an infrastructure failure, never generated substitutes. HTML tables retain blank cells; PDF text preserves readable wording and table boundaries. Independent human transcription, administrative, Arabic and bilingual-equivalence reviews remain pending. Hashes preserve bytes; they cannot establish official accuracy or current law.

Run `python3 scripts/run_government_software.py` from the repository root for 18 authored controls in each tool-language condition. Run `python3 -m domains.government.scenarios.lb_civil_extract_inquiry.build_full_corpus --check` to check complete extraction reproducibility. These are software tests, not API observations or human approval. The [API guide](../../../../docs/government/model_api.md), [execution diagram](../../../../docs/government/task1_execution.md) and [design rationale](../../../../docs/government/task1_design.md) explain the current contract. The [live API pilot](../../../../docs/government/task1_live_pilot_01.md) completed both tool-language conditions; formal human review remains pending. Task 1 has one active implementation, identified by its task ID. Archived experiments retain their original metadata, frozen commits and source/code hashes for exact reconstruction.

Capture dates are 25 October 2026; publication/effective dates are not established. This is bounded text retrieval, not live-web research or PDF vision. The public development item remains in leakage group `LB-DGCS-ELECTRONIC-INDIVIDUAL-EXTRACT` in `dev`; renaming or software changes do not create another benchmark task or grant release admission.
