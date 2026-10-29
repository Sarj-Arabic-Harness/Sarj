# Egyptian document-attestation guide with a scope correction

`GOV-TA-EG-001-ar`, is an executable **development draft**, not an admitted or human-approved benchmark item. It uses a byte-preserved [Egyptian MFA page](https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure), an authored Arabic guide request, and an authored later change of requested document format. No applicant, official transaction or government API is simulated.

The model prepares and saves a general guide covering a provincial Health-office paper birth certificate, an electronic criminal-status certificate, and their translations. After the first successful save, the runtime delivers a request to switch the criminal certificate to ordinary paper while preserving the birth section exactly. The model must save the revision. Both drafts are evaluated; a correct final draft cannot hide an incorrect first draft.

Five local tools are available: `list_documents`, `search_documents`, `read_document`, `read_guide`, and `save_guide`. The actual versioned artifact store starts empty in [db.json](db.json). The full retained HTML body is available through arbitrary line windows and generic text search: 172 lines, all 193 nonempty body text nodes, all 8 tables (46 rows/85 cells), 65 links and 29 image references. Neutral page/line addresses do not mark approved evidence. The model selects which source text supports its answer. Save operations accept free text without checking the answer; an incorrect but structurally valid draft also triggers the correction. No reading sequence or mandatory reread is imposed.

The task elicits tool use, source grounding, state tracking within the current dialogue and local store, and correction. It does not claim clarification, cross-session memory, recovery, multi-tool planning or cross-application execution. Its primary coverage family is F02's consequential-correction variant; preparation alone does not earn F03 planning coverage.

Read [the task explanation and execution diagram](../../../../docs/government/egypt_attestation_task.md), [evaluation protocol](evaluation_protocol.md), [private reference criteria](reference.json), [example drafts](reference_answer.md), and [source provenance](evidence/README.md). Private references and fixtures are not model input. Source, Arabic, interpretation, rights and tool-equivalence review remain pending.

Run authored software checks from the repository root:

```bash
python3 scripts/run_attestation_software.py
python3 -m unittest tests.test_attestation_tools tests.test_attestation_checks
```

The first command exports both language conditions, actual local guide revisions, full traces, input snapshots and pending evaluations under `runs/attestation-software-*`. Its deliberately labelled fixture grades exercise score aggregation; they are not model answers or human ratings. It makes no API calls. The shared API runner supports this task with `--task-id GOV-TA-EG-001-ar`. The separate `scripts/grade_attestation.py` applies an actual completed human review to matching retained inputs. See the [API protocol](../../../../docs/government/egypt_attestation_api.md) for commands, run evidence and the distinction between a valid model failure and an infrastructure error.

Arabic and English conditions translate tool documentation and ordinary errors while fixing identifiers, schemas, complete source text, Arabic request, correction, and evaluator. See [conditions.json](conditions.json). Language-equivalence assertions validate structure and known responses; independent linguistic equivalence remains a human review item.

The active citation interface is the complete-document method used by Tasks 1 and 5: `[EG-MFA-AUTH#p1:L99-L100]`, for example. Any existing range is eligible if fully observed before the saved draft or public message; several earlier search/read windows may jointly cover it. Each saved draft requires citations, while a final storage confirmation need not repeat them. Semantic support still needs review. [Complete text](documents/complete_text.md) and [full corpus](full_sources.json) are generated independently of private references. Rebuild/verify with `python3 -m domains.government.scenarios.eg_document_attestation.build_full_corpus --check`.

The prior [live pilot](../../../../docs/government/egypt_attestation_live_pilot_01.md) used the old selected-passage interface. It remains immutable historical evidence and does not test this migrated interface. Internal revision 2.0 distinguishes the changed contract; the task name remains Task 2. The [new complete-document API pair](../../../../docs/government/egypt_attestation_live_pilot_02.md) completed both episodes normally with all deterministic checks passed. Full outputs and original review templates are retained; human semantic/Quality review remains pending.
