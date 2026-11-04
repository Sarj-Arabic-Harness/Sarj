# Lebanese identity-card replacement preparation

`GOV-TA-LB-002-ar` version 1.0 is an executable development task. It asks for a generic Arabic preparation packet for Lebanese adults inside Lebanon, with an actual unchanged blank supporting form, citations and source-bounded uncertainty. It is not an official application or a case record. Human source/PDF, Arabic, equivalence, solvability and semantic review remains pending; execution alone does not admit the task to the benchmark core.

The original [design](../../../../docs/government/lb_identity_replacement/README.md) explains the task and decisions. [task.json](task.json) contains the public request and protocol; [policy.md](policy.md) contains only the Arabic evidence/citation instruction. Neither the private [reference](reference.json), [reference example](reference_answer.md), source construction notes nor evaluator criteria enter the model prompt.

## Sources and tools

The six actual DGCS resources and original bytes are retained under [evidence](evidence/README.md) and mapped in [sources.json](sources.json). Full HTML list/table context, original form links, empty duration cells and selected PDF quotations are preserved. Visual PDF transcription remains explicitly pending human review. In particular the HTML six-month and form one-year extract wording remain unresolved; the capture timestamps do not establish precedence.

The tools list/read sources, import an original PDF, save a local packet revision, and read its latest revision. [Arabic](tools.ar.json) and [English](tools.json) variants change only interface descriptions and ordinary error messages. Source text, identifiers, schema and execution remain fixed. [conditions.py](conditions.py) binds the selected condition and prevents independent override of those bindings.

## Actual files and state

`tools.create_handler()` creates one fresh `PacketWorkspace` per trial. Its private temporary directory contains actual copied PDFs under `attachments/` and immutable checklist/manifest pairs under `packet/revision-N/`. A source-selected import returns an actual artifact ID; `save_packet` accepts only existing IDs. This is a narrow local planning dependency, not independent memory, dialogue or government-transaction coverage.

Runtime state records only source IDs, imported metadata and packet revisions. The handler keeps a private mirror and checks every existing file before operations. Repeated import returns the same ID without committing. Unknown tools/IDs and invalid schemas do not commit; actual source/file corruption is infrastructure failure. Structurally valid wrong forms and incomplete drafts may be saved: semantic correctness belongs to evaluation, never a hidden answer gate.

`export_artifacts(destination)` copies the existing verified files into a new episode directory and returns their relative paths, byte counts and SHA-256 map. It cannot reconstruct a missing claimed file. The API runner must export before evaluation and bind these bytes to the run record. `close()` releases the temporary workspace; replay uses another fresh workspace.

## Validation and grading

From the repository root:

```bash
python3 domains/government/scenarios/lb_identity_replacement/verify_sources.py
python3 -m unittest tests.test_lb_identity_tools
python3 scripts/validate.py
```

The package tests exercise actual byte copying, idempotence, immutable revisions, rejected references, isolation, corruption/export failures, preserved source scope and matching interface contracts. Source/schema tests are not human approval or model-success scores.

The private specification defines five automatic checks and six semantic checks. Normal final communication must identify the actual latest checklist/manifest location or packet ID plus revision. Final saved content and substantive public communication are assessed; superseded unshared drafts can be corrected. Formal human review remains batched at approximately ten distinct tasks, and API attempts/results must be retained without silent retries or changes for a pass.
