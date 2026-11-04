# Task 5 design: Jordan birth-document comparison

**This is the original source-mapped design for `GOV-GI-JO-001-ar`, frozen at commit `799932a`.** The subsequent [runtime/API protocol](../jordan_birth_api.md), [software validation](../jordan_birth_validation.md) and [actual pilot](../jordan_birth_live_pilot_01.md) record implementation and experiment results. Both attempted model answers exceeded the message limit; the original design criteria remain unchanged. The four previous tasks and their experiments are unchanged. The user authorized this design on 29 October 2026 while the four-task human-review checkpoint remains unresolved. No human approval or API result is implied.

The model will answer a natural Arabic request comparing a domestic birth notification, a notification from abroad and a foreign birth certificate. It must use actual CSPD evidence to explain authentication/translation and late-registration/court treatment, then link and summarize the real blank form. The request contains no applicant dates, identities or official case record.

Start with the [exact Arabic request](user_request.md). Review the [specification](specification.json), [private source-to-answer map](source_map.json), [authored reference example](example_answer.md) and [evaluation protocol](evaluation_protocol.md). The example is authored for construction; it is not an API response.

## Actual resources

The retained service HTML and official PDF were captured on 25 October 2026. Their original bytes match the existing archive. [Original resources](evidence/README.md), [full corpus](full_sources.json) and [numbered complete text](documents/complete_text.md) include 207 HTML lines and 34 PDF lines: **2 documents, 2 pages, 241 lines**. Every nonempty HTML body text node is covered, including navigation and the entire service table. The PDF has a complete readable-text visual transcription and its full page render. Text-only access does not test model PDF vision; independent transcription/content review remains pending. Linked resources are not silently fetched or invented.

## Decisions and justification

| Choice | Reason and implementation |
| --- | --- |
| Jordan and this procedure | The selected candidate adds a fourth jurisdiction and a consequential distinction: foreign notifications and certificates receive different treatment in the same official guidance. It is not a new country-performance sample or a planning/memory task. |
| General document comparison | Actual resources support category comparison; no legitimate personal birth dates/documents were supplied. The Arabic request asks for useful general guidance without fabricated citizens. |
| Include the actual form | Its printed note and field groups are explicitly requested. Comparing the form with service guidance gives a real reason to inspect both; no forced reading sequence is specified. |
| Full documents and neutral addresses | Carry forward Task1’s complete-document approach. The model can discover any line and choose its own evidence; private marked spans do not become tool results or rankings. |
| Three read-only tools | [English](tools.json)/[Arabic](tools.ar.json) contracts define list, full-text search and arbitrary page/line reads. Identifiers and schemas match; documentation and ordinary error prose differ. [Conditions](conditions.json) remain design artifacts until implemented. |
| Minimal Arabic instruction | The shared [instruction](instruction.md) states grounding/citation format only. No extra context, answer outline, relevant-line map or prescribed solution enters the initial API input. |
| Preserve genuine uncertainty | The 30-day boundary and elapsed-time wording differ. Generic court conditions coexist with scoped exceptions. The key reports these facts without inventing precedence or current law. Difficulty should come from correct scope, not from being forced to guess an ambiguous answer. |
| No artificial memory or transactions | Conversation history can retain retrieved evidence; no citizen DB, persistent memory, write operation or user simulator is needed for the requested outcome. |
| Separate automated and human evaluation | Address validity and source integrity can be checked mechanically; correctness, completeness and entailment require semantic review. See [planned controls](evaluation_cases.json). |
| Stable task identity on the existing branch | Continue on `government-domain`; reserve one task ID. Git commits/hashes record later changes. No task-version suffix or new branch is needed for this design. |

## Planned execution boundary

```mermaid
flowchart LR
    Q["Arabic request + short instruction + limits + selected tool definitions"] --> M["Model API"]
    M -->|"Chosen call"| T["Allowed list / search / read tools"]
    T --> D["Complete retained CSPD text"]
    D -->|"Requested observations"| M
    M --> A["Arabic comparison + model-selected citations"]
    A --> E["Automatic checks + separate semantic review"]
    K["Private criteria and evidence map"] --> E
```

This is a design diagram. The Jordan runtime, API calls and run record do not exist yet. Reuse the existing runtime/evaluator and create `domains/government/scenarios/jo_birth_document_scope/` only at implementation; register it afterward. The full-source extraction currently reuses a hash-pinned generic function in Task1’s corpus module without loading Task1 data or answer criteria. Generalize that shared utility deliberately at implementation if needed; no existing runtime is refactored by this design.

## Original design verification and subsequent implementation

The commands below describe the original design checkout (`799932a`), whose validator intentionally asserts that no Jordan runtime is registered yet. Use the runtime package documentation for current execution checks. From that frozen repository root:

```bash
python3 docs/government/jo_birth_document_scope/verify_sources.py --check
python3 docs/government/jo_birth_document_scope/validate_design.py
python3 scripts/validate.py
```

See [validation](validation.md) for actual outcomes. These checks verify construction/integrity, not administrative truth, task completion or model performance. Next: implement the specified package and meaningful software controls, then freeze and run the paired API pilot. Source/Arabic, transcription, tool-equivalence, independent solvability and human episode grading remain separately pending. Reuse follows the previously inspected POLIS/ZUS conditional-procedure methodology; no foreign government facts or ready-made Jordan task were imported.
