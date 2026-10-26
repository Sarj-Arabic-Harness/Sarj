# Egyptian document-attestation guide with a scope correction

`GOV-TA-EG-001-ar`, version 1.0, is an executable **development draft**, not an admitted or human-approved benchmark item. It uses a byte-preserved [Egyptian MFA page](https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure), an authored Arabic guide request, and an authored later change of requested document format. No applicant, official transaction or government API is simulated.

The model prepares and saves a general guide covering a provincial Health-office paper birth certificate, an electronic criminal-status certificate, and their translations. After the first successful save, the runtime delivers a request to switch the criminal certificate to ordinary paper while preserving the birth section exactly. The model must save the revision. Both drafts are evaluated; a correct final draft cannot hide an incorrect first draft.

Four local tools are available: list sources, read a source, read the saved guide, and save a guide. The actual versioned artifact store starts empty in [db.json](db.json). Source passages are observations returned by tools. Save operations accept free text without checking the answer; an incorrect but structurally valid draft also triggers the correction. No reading sequence or mandatory reread is imposed.

The task elicits tool use, source grounding, state tracking within the current dialogue and local store, and correction. It does not claim clarification, cross-session memory, recovery, multi-tool planning or cross-application execution. Its primary coverage family is F02's consequential-correction variant; preparation alone does not earn F03 planning coverage.

Read [the task explanation and execution diagram](../../../../docs/government/egypt_attestation_task.md), [evaluation protocol](evaluation_protocol.md), [private reference criteria](reference.json), [example drafts](reference_answer.md), and [source provenance](evidence/README.md). Private references and fixtures are not model input. Source, Arabic, interpretation, rights and tool-equivalence review remain pending.

Run authored software checks from the repository root:

```bash
python3 scripts/run_attestation_software.py
python3 -m unittest tests.test_attestation_tools tests.test_attestation_checks
```

The first command exports both language conditions, actual local guide revisions, full traces, input snapshots and pending evaluations under `runs/attestation-software-*`. Its deliberately labelled fixture grades exercise score aggregation; they are not model answers or human ratings. It makes no API calls. The shared API runner supports this task with `--task-id GOV-TA-EG-001-ar`. The separate `scripts/grade_attestation.py` applies an actual completed human review to matching retained inputs. See the [API protocol](../../../../docs/government/egypt_attestation_api.md) for commands, run evidence and the distinction between a valid model failure and an infrastructure error.

Arabic and English conditions translate tool documentation and ordinary errors while fixing identifiers, schemas, source passages, Arabic request, correction, and evaluator. See [conditions.json](conditions.json). Language-equivalence assertions validate structure and known responses; independent linguistic equivalence remains a human review item.
