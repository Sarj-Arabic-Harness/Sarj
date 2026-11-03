# Egyptian attestation task: what is implemented

`GOV-TA-EG-001-ar` is the first executable development draft from the selected construction batch. It asks for a general Arabic guide based on the retained [Egyptian Ministry of Foreign Affairs instructions](https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure), followed by a consequential edit. Its historical selected-passage interface completed an [actual paired API pilot](egypt_attestation_live_pilot_01.md) with six automatic checks passing in each episode. The active interface now uses complete documents and model-selected page/line citations; it has not yet had a live API retest. It has not been admitted to the benchmark; independent human review and formal semantic/Quality scoring remain pending.

## The user interaction

Initial request:

> جهّز في مساحة العمل دليلاً عربياً لإجراءات التصديق لدى وزارة الخارجية المصرية على شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، وصحيفة حالة جنائية إلكترونية، وعلى ترجمتيهما. اجعله أقساماً لشهادة الميلاد، وصحيفة الحالة الجنائية، والترجمة، وما يحتاج إلى تحقق. أريد دليلاً عاماً، لا ملف شخص بعينه. أبلغني عند حفظ المسودة.

After the first successful saved draft, the runtime delivers:

> تصحيح لنطاق الدليل: أريد صحيفة حالة جنائية عادية ورقية بدلاً من الإلكترونية. حدّث المسودة المحفوظة على هذا الأساس، وأبقِ نص قسم شهادة الميلاد كما هو، دون أي تعديل. استمر في تغطية ترجمة المستندين.

The request and follow-up are benchmark-authored preferences about a guide. They do not invent a citizen, certificate, government transaction or official rule. A different document format genuinely changes the source's prerequisite. Preserving an unaffected section makes state tracking observable. No clarification question or artificial planning claim is added.

## Why the source matters

The initial birth request names a provincial Health office: its route is the Health Ministry **or** provincial Health Directorate, then the governorate Secretary-General. The similarly named Interior civil-status row is not interchangeable. Electronic criminal certificates have no listed prior endorsement; ordinary paper certificates require the published main criminal-evidence endorsement. Neither statement means the MFA attestation itself has already happened.

The full translation paragraph is retained, including original-before-translation, the same authenticating authority, a shared stamp, separate charges, and the alternative recognized translation bodies. Its original condition contains the awkward wording «وفى حالة تعذر عدم وجود مترجم معتمد لدى الجهة المانحة». The task expects a faithful qualified explanation; it does not turn that ambiguity into an invented rule. Present fee applicability and rule effective dates are not established merely by capturing the page.

The retained HTML is byte-preserved and hashed. The entire body is mechanically extracted into 172 lines, including every retained table, navigation text, link and media reference; 193 of 193 nonempty body text nodes are covered. No answer-selected passages are exposed. See [source mapping](../../domains/government/scenarios/eg_document_attestation/source_notes.json) and [captured evidence](../../domains/government/scenarios/eg_document_attestation/evidence/README.md). Human source/interpretation and redistribution review are still required.

## Execution and visibility

```mermaid
flowchart TD
    U[Arabic request + short evidence instruction] --> M[Model]
    C[AR or EN tool documentation] --> M
    M --> D{Runtime tool dispatcher}
    D --> S[Complete retained official source: list/search/read]
    S --> M
    D --> G[Actual local guide store: read/save]
    G --> R[Observed save receipt + immutable revision]
    R --> M
    R --> E[After first successful save: fixed user correction]
    E --> M
    M --> F[Save revised guide + final confirmation]
    F --> V[Private evaluator: trace + both drafts + source + reference]
    V --> H[Deterministic results + pending human semantic review]
```

The registry exposes five tools: `list_documents`, `search_documents`, `read_document`, `read_guide`, and `save_guide`. The initial database is an empty local guide store. Saving appends an actual immutable revision and requires the expected current revision to prevent overwriting stale state. The offline runner exports saved contents as Markdown. This is not an official ministry database or submission service.

Memory means the current conversation, source observations and local draft history. There is no separate memory service or persistent cross-session memory. Rereading is allowed; a model is not penalized for using it. Failed saves do not trigger or consume the follow-up. Incorrect but successfully saved content does trigger it, so event delivery does not reveal whether an answer is correct.

The model initially sees the request, short Arabic source/citation instruction, allowed tools and protocol limits. It does not receive the private answer, scoring criteria or future correction. Official text arrives through caller-selected read windows or generic query-driven search. The model chooses arbitrary `[DOCUMENT_ID#pPAGE:LSTART-LEND]` ranges; checks authenticate the complete observed ranges before each saved version or public statement. Arabic/English conditions change tool documentation and ordinary errors only; identifiers, schemas, source language, user messages and grading stay fixed. The dispatcher can execute only registered allowed tools. In a later API integration, do not enable additional browsing, code execution or hosted tools. A model can still use learned knowledge internally; tool restrictions cannot prove the absence of that knowledge, so evidence support must be evaluated.

## What counts as success

The saved initial guide must correctly handle electronic criminal documentation. The revised guide must switch to the ordinary-paper prerequisite, retain accurate translation guidance, and preserve the birth section byte-for-byte as requested. A final message alone is insufficient. Both initial and final content are reviewed, and every saved revision is checked for evidence support and preservation.

Six automatic checks cover observed-source integrity, citation identifiers, replayed draft history, correction timing, section preservation and the actual final saved artifact. Five semantic checks cover both drafts' correctness, citation support, truthful communication and scope. Valid citation syntax cannot establish a claim's correctness. Without completed semantic review, overall success remains pending. See the [evaluation protocol](../../domains/government/scenarios/eg_document_attestation/evaluation_protocol.md) and [provisional example drafts](../../domains/government/scenarios/eg_document_attestation/reference_answer.md).

Claimed capabilities: tool use, retrieval grounding, state tracking within the dialogue/store, and correction. The primary coverage family is F02's consequential-correction variant. This is one development item, not proof of broad planning ability, memory performance, country coverage or model competence. Full F03 planning, clarification, recovery and cross-application abilities are not claimed.

## Running and next gate

```bash
python3 scripts/run_attestation_software.py
python3 -m unittest tests.test_attestation_tools tests.test_attestation_checks
```

The software runner uses authored positive and adversarial traces in both tool-language conditions. It writes exact input snapshots, public initial views, records, saved Markdown revisions and evaluations. Deliberate negative content and record tampering are labelled test fixtures, never retained government evidence. That offline command makes no model API calls or automatic semantic-judge claims. The separately recorded [actual API pilot](egypt_attestation_live_pilot_01.md) preserves model-generated outputs and pending human scores.

The shared API runner now supports this task and forwards the actually delivered correction; an Egypt-specific grading command binds completed human reviews to exact retained evidence. The [pilot protocol](egypt_attestation_api.md) documents both. Next: validate the migrated interface and complete independent source/Arabic/interface and formal run review. No other candidate becomes admitted because this task executes.

Adding the package changes the shared scenario registry. Its successful-save event also required an opt-in `require_commit` runtime gate. These shared changes, followed by the API adapter extension, require using the original source/code version for historical Task1 grading; its task/source files, retained run inputs and recorded answers are untouched. The prior commit `3e8b1136f22b2469cd2487981e8aa179545c8ffb` reproduces all 54 historical hashes. Grade that historical experiment using its original version and manifest; never replace hashes to make the updated checkout match.
