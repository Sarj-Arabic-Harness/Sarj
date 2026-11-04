# Task 1 revision 2.0: a natural question with minimal instructions

Revision 2.0 of `GOV-GI-LB-001-ar` was implemented on `government-benchmark-lebanon`, subsequently renamed `government-domain`; its task ID is unchanged. It remains one development task with two tool-language conditions. This revision tests source retrieval and grounded Arabic answering over the same four captured DGCS resources. It does not test autonomous web research, raw-PDF reading or government transactions.

## What the model receives

The user message is exactly:

> أريد الاستعلام عن الحصول على بيان قيد إفرادي إلكتروني داخل لبنان. أين أقدّم الطلب للمرة الأولى، وهل يمكنني الحصول عليه لاحقاً من مكان السكن؟ ما المستندات المطلوبة في كل حالة، وهل يختلف الإجراء إذا تغيّرت بيانات القيد بعد إصدار البيان السابق؟ أريد أيضاً رابط نموذج الطلب الرسمي، ومعرفة الرسوم ومدة الإنجاز بحسب المصادر المتاحة. أريد معلومات فقط، من دون تقديم طلب.

The shared instruction is exactly:

> أجب عن سؤال المستخدم بالعربية اعتماداً على المصادر المتاحة عبر الأدوات. أرفق إحالات إلى المقاطع التي تدعم إجابتك بصيغة [SOURCE_ID#PASSAGE_ID]، ووضّح ما لا تكفي الأدلة لتحديده.

This instruction defines language, evidence use and citation format. It gives no procedure, fee interpretation, list of required documents to read or expected conclusion. `policy.md` and `policy_ref` remain legacy repository names for compatibility; this text is an experiment instruction, not a government policy. There is no `agent_input.context` in revision 2.

The separate runtime message is exactly:

> حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 20 إجراءً، منها 12 استدعاءً للأدوات، خلال 180 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 6000 حرفاً.

These are execution limits the model needs to know. They do not explain how to solve the question. The two native function definitions are `list_source_documents` and `read_source_document`. Purpose, parameter, result-field and error explanations use the selected tool language. Schema keys and callable identifiers stay stable. Successful results contain the unchanged official passages and source metadata. No answer key, rubric, required reading list or source passage is in the initial prompt.

The API `instructions` field contains the short shared instruction once per request. `input` begins with the runtime developer message followed by the plain user question, then accumulates real model outputs and tool results. The full internal `public_view()` is saved for auditing but is no longer serialized into the user message. Saved `api_calls/*.request.json` files are authoritative for actual submitted input.

## Decisions and reasons

| Decision | Reason | Implementation |
| --- | --- | --- |
| Remove the extra context and long task-specific policy | They named the retrieval route and explained conclusions the model should discover. | `task.json` and `policy.md`. |
| Ask about fees and time without quoting the no-additional-amounts phrase | The question should elicit an evidence-based answer without announcing the interpretive problem. | Natural Arabic `agent_input.user_request`. |
| Use the same short Arabic instruction and runtime limits in both conditions | Arabic is the task language; a language comparison must hold other inputs fixed. | API adapter and condition manifest. |
| Retain neutral tool interface documentation in both languages | Calling a tool requires its capabilities, arguments and output contract. Those are interface information, not a solution outline. | Both tool catalogs; native API descriptions include result/error contracts. |
| Replace a mandatory source list with observation-integrity checking | A valid answer can use different sufficient evidence paths. Authentic reading and semantic sufficiency are separate questions. | `checks.py`; private `source_support` rubric. |
| Revise A6–A8 to match the natural question | Current-fee uncertainty, printed figures and timing are requested; reciting a particular phrase or mentioning a blank cell is not compulsory. | Private `reference.json`. |
| Keep every official document, passage and metadata field unchanged | The user requires real sources. Prompt revisions must not create government evidence. | Existing `db.json`, source notes and retained originals. |
| Record a new revision and preserve earlier runs | A changed prompt and rubric require fresh experiments; earlier results cannot be reassigned to v2. | Task version `2.0`; condition `gov-tool-interface-v2-minimal-ar`; adapter `government-responses-v3-minimal-ar`. |

## What is scored

Three automatic checks establish that authentic source reading occurred, citations refer to intact observed passages, and source state remained unchanged. They do not determine whether the answer is complete or supported semantically.

Private review assesses the requested procedure/documents, changed-record case, form link, documented fees, current applicability and processing time, plus citation support, inquiry boundaries and truthful Arabic communication. A citation can identify associated metadata returned with the passage: for example, F1 identifies the form and its document metadata contains its URL. The reference answer is an example, not a required script.

The software fixtures exercise two sufficient alternatives: leaflet + form + civil-office, and introduction + leaflet + civil-office. An incomplete but faithfully cited answer passes observation/citation integrity and fails answer completeness. Fixture labels verify evaluation plumbing; they are not human judgments or model results.

## Current and historical evidence

The original guided-v1 `gpt-6-astra` pair remains preserved in [live pilot 01](live_pilot_01.md). Its results cannot establish v2 performance or a before/after language effect. Historical grading must use its captured task/code/source revision; the current grader rejects mismatched versions.

Revision 2 now has an [actual paired API pilot](live_pilot_02.md), with both episodes completed and all automatic checks passed; independent human run grading remains pending. The [validation report](task1_validation_v2.md) records the earlier offline verification. A fresh Arabic/English pair must use this same frozen revision, model and settings, with isolated histories and all attempts retained. Independent administrative, Arabic, PDF-transcription and bilingual review remain pending. The task remains an unadmitted development item.

Locally generated, unsubmitted request previews expose the complete input, including tool documentation: [Arabic tool interface](../../../../runs/government-v2-prompt-preview-20261025T204125.465228Z/ar.request-preview.json) and [English tool interface](../../../../runs/government-v2-prompt-preview-20261025T204125.465228Z/en.request-preview.json). No credentials or hosted-model calls were used to create them.
