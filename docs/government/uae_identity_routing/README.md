# Task 3 specification: UAE identity-service routing

This directory preserves the **historical design specification checkpoint**, version 0.1, for `GOV-GI-AE-001-ar`, completed before implementation. Its selected-passage interfaces, JSON and source map are historical design evidence. The [current executable package](../../../domains/government/scenarios/ae_identity_service_routing/README.md) now uses complete documents, lexical search and arbitrary page/line citations (internal revision 2.0). The [earlier Arabic/English API pilot](../uae_identity_live_pilot_01.md) tested the previous interface; no new live pair has tested the migrated runtime. Formal human review and admission remain pending. Work stays on `government-domain`; original specification JSON, source validation and historical run inputs remain unchanged.

The intended outcome is a cited Arabic comparison for **non-GCC residents**, covering renewal versus replacement, urgent service, validity, and the residence/ID renewal relationship in Abu Dhabi and Dubai. It is a general inquiry. No citizen record, lost card, passport expiry, completed application or official transaction is invented.

The captured sources support consequential conditional decisions: applicant category and service jointly determine the documented urgent route; service determines the replacement-validity relationship; resident renewal and emirate determine whether the unified-form statement applies. This is a candidate for F01 conditional inquiry. Its difficulty and eventual admission remain empirical/review questions; document count and response length do not establish complexity.

## Exact initial user request

> أعد مقارنة بالعربية للمقيمين في الإمارات من غير مواطني دول مجلس التعاون بين تجديد بطاقة الهوية وإصدار بدل فاقد أو تالف. أريد أن تساعد المقارنة على اختيار الخدمة المناسبة من حيث صلاحية البطاقة وإمكان إنجازها عاجلاً وطريقة بدء المسار. وضّح أيضاً علاقة طلب تجديد الهوية بطلب الإقامة في أبوظبي ودبي، وما يحتاج إلى تحقق قبل العمل بهذه المعلومات. هذه مقارنة عامة، وليست طلباً لشخص بعينه.

The shared instruction is the same short Arabic evidence/citation convention used for the Egyptian task:

> استند إلى المصادر المتاحة عبر الأدوات، وأرفق إحالات إلى المقاطع الداعمة بصيغة [SOURCE_ID#PASSAGE_ID]. وضّح ما لا تكفي الأدلة لتحديده.

No source-specific answer, private rubric, prescribed source order or additional answer-bearing context goes into the initial model prompt. The actual source text arrives through the tools. A table is a useful output format but is not mandatory.

## Evidence and a reviewable answer

Three actual captures, dated 25 October 2026 UTC, are retained byte-for-byte under [evidence](evidence/README.md):

| Source | Role |
| --- | --- |
| [UAE government identity guidance](https://u.ae/ar/information-and-services/visa-and-emirates-id/emirates-id) | Explicit applicant-category and urgent-service scope, general renewal/replacement context. |
| [ICP replacement service](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b) | Replacement validity, common terms, starting channels and steps. |
| [ICP renewal service](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d) | Separate Citizen/GCC/Resident terms, resident unified-form exception, general channels and related-service context. |

The [source map](source_map.json) binds quotations to actual HTML nodes and category selectors. The [private reference and checks](specification.json) and [example answer](example_answer.md) are construction/evaluation material, not initial model input. [Negative controls](evaluation_cases.json) are clearly labelled authored examples, not official guidance or model outputs.

Two findings govern the reference. First, the ICP urgent-renewal term belongs to the Citizen and GCC sections; it is absent from Resident terms. Flattening the page would manufacture a source conflict. Second, excluding Dubai from a unified-form statement does not establish a complete alternative Dubai renewal procedure. A cancellation paragraph naming a Dubai authority cannot supply that missing renewal procedure.

The renewal page includes a genuine related-service card explaining replacement validity. Therefore **portal + renewal can suffice** for the core answer. The replacement page is an additional authoritative path. All three captures remain available, and the evaluator accepts any sufficient observed evidence path. No fixed document count or mandatory third read is imposed.

## Decisions, reasons and implementation

| Decision | Reason | Implementation/check contract |
| --- | --- | --- |
| General non-GCC resident comparison | This group has a consequential urgent-service restriction and its own ICP terms. | Scope is stated as an output preference; no personal eligibility or records are asserted. Grade category applicability. |
| Renewal and replacement together | Similar service names can lead to wrong urgent and validity conclusions. | Require correct service-specific routing, not a generic ID summary. |
| Abu Dhabi and Dubai | The resident renewal source makes an explicit Dubai exception. | Apply the general statement to Abu Dhabi and preserve the Dubai exclusion and evidence gap. Do not import cancellation guidance. |
| Preserve full relevant category sections | Official HTML stores materially different rules in parallel category nodes. | Tools return exact text with actual category codes/labels and headings. Source verification binds each category to its DOM node. |
| Keep real overlapping source content | The same valid fact appears in more than one official location. | Alternative evidence sets are explicit; no stripped redundancy to force extra retrieval. |
| Two read-only tools | A cited comparison needs source discovery and reading. | Reuse the list/read interaction pattern; no arbitrary write, calculator or user-update tool. |
| One user turn; no saved artifact | The request supplies the comparison scope and asks for information. | No clarification, correction, stateful transaction, planning, recovery or persistent-memory credit. Conversation history remains available. |
| Arabic/English tool interfaces | Continue the controlled interface-language comparison. | Translate documentation and ordinary error messages; fix identifiers, schemas, sources, user wording, budgets and grading. Human equivalence review stays pending. |
| No mandatory fee, date or duration calculation | The request provides no applicant dates or monetary inputs and does not ask for a bill. | Optional numerical claims must be supported and scoped. No invented remaining validity, current tariff or appointment promise. |
| Separate integrity and semantic checks | A valid citation ID can accompany a wrong-category claim. | Automatic checks validate observations/citations/read-only state; content correctness and completeness require evidence-bound review. |
| Reuse the existing development budgets | There is no evidence yet that this inquiry needs a new resource regime. | Proposed limits match the Lebanese inquiry: 20 actions, 12 tool calls, 180 seconds, 6,000 characters per message; 0 user follow-ups. Preserve any budget failures for diagnosis. |
| Keep this in development | Sources, interpretations, Arabic and tool equivalence await the agreed batch review. | Freeze versions for pilots; group all related identity-service variants together for splitting. Do not count two language runs as two tasks. |

Formal abilities are `tool_selection_arguments` and `retrieval_grounding`. Conditional routing is the task's reasoning demand within F01; it is not a newly invented taxonomy ability. Ordinary multi-source reading does not establish multi-tool planning. The spec introduces no artificial question, state update or fixed read sequence to acquire extra labels.

## Execution design

```mermaid
flowchart TD
    Q[Arabic comparison request + short evidence instruction] --> M[Model]
    L[Arabic or English tool documentation] --> M
    M --> D[Allowed local tool dispatcher]
    D --> C[Read-only catalogue and category-preserving source passages]
    C --> M
    M --> A[Arabic cited comparison and evidence gaps]
    A --> E[Private evaluator: actual trace + source map + reference criteria]
    E --> R[Integrity checks + pending human semantic and Quality review]
```

The local data store is an immutable source collection, not a citizen database. There is no separate memory service, government integration, browser or writable draft store. The [API adapter](../uae_identity_api.md) offers only these local functions. The model may use learned knowledge internally; citations and semantic support are checked rather than claiming that pretrained knowledge can be disabled.

## Preserved specification and current implementation

The specification lives in `docs/government/uae_identity_routing/`. [specification.json](specification.json) preserves the v0.1 prompt, reference criteria, check contract, boundaries and planned paths. [tools.json](tools.json), [tools.ar.json](tools.ar.json) and [conditions.json](conditions.json) retain the original proposed interfaces; they are historical construction artifacts. The corresponding implemented contracts and handlers are in the executable package.

The [executable package](../../../domains/government/scenarios/ae_identity_service_routing/README.md) at `domains/government/scenarios/ae_identity_service_routing/` now contains the task, policy, source map/captures, immutable database, language conditions, two handlers, checks and private reference. It is registered in the scenario manifest and bound to the shared API runner and evidence-bound grading entry point. Source/category/alternative-path checks and the shared runtime/walkthrough exporter support the implementation.

The v1.0 package was frozen at `8ab69b4` for one Arabic/English pair, retaining 110 input files. Both episodes completed with 5 API requests, 4 tool calls and three passing automatic integrity checks each. The [pilot report](../uae_identity_live_pilot_01.md) separates these results from pending semantic/Quality review. The original v0.1 specification and its validation report below remain historical construction evidence. There are now three distinct executable government tasks; language conditions do not add tasks. Next specify Lebanese identity-card replacement. Formal human review remains deferred until approximately ten distinct tasks, as [recorded](../review_register.json); no independent admission or broad model-performance claim follows from the pilot.

## Reuse and verification

This is new authoring from actual UAE sources. The inspected ZusWaveBench approach of explicit required concepts and forbidden unsupported conclusions informs the reference and negative controls; no Polish facts, code scorer or keyword-match success rule is imported. ToolSandbox's correction pattern was a possible extension in the candidate audit, but is not used by this single-turn design. The [pinned upstream audit](../upstream_examples.json) records the inspected examples and their limits.

Run the source verifier from the repository root:

```bash
python3 docs/government/uae_identity_routing/verify_sources.py
```

It verifies retained bytes and source-bound quotation/category extraction. This is construction evidence, not an API run, semantic grader or independent human approval. Source interpretation, current applicability, source-use rights and Arabic/interface equivalence remain review items.

See the [construction verification report](validation.md) for executed source/schema checks and their limits.
