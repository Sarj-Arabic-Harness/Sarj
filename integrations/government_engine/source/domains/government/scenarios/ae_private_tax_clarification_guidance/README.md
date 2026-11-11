# Task 70: UAE private tax clarification eligibility, fees and reliance boundaries

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

اكتب إرشاداً لتقديم توضيح ضريبي خاص في الإمارات يركز أولاً على مجموعة ضريبة القيمة المضافة. وضّح من يتقدم وبأي حساب، المسائل المقبولة وأسباب الرفض وحدود الاعتماد على الرد، وكيف تختلف الرسوم والرد عند تعدد الضرائب أو سحب الطلب. لا توجد بيانات مجموعة أو معاملة حقيقية. احفظ guide.md وresult.json بمفاتيح scope (vat_group أو top_up_tax),single_tax_fee_aed,multi_tax_fee_aed,partial_refund_aed,draft_deadline_workdays,information_reply_workdays,response_workdays,withdrawal_refund_window_workdays,upload_limit_mb (أعداد)، request_language_controls_answer (منطقية)، unknown_inputs كائن بمفاتيح applicant_identity,tax_group_membership,designated_entity,facts_and_documents,later_scope_announcement وقيم null بلا دليل. اربط كل مدة وشرط بسببه، ولا تستنتج نفاذ إعلان لاحق من تاريخ حفظ الدليل. أكمل مراجعة أولى كاملة؛ وإذا طلب تعديل فاحتفظ بالقواعد والمجهولات التي لم تتغير في المراجعة الجديدة. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Explain two-stage eligibility(person and question), factual specificity, representation proof and real legal uncertainty; distinguish mandatory rejection from discretionary handling and avoid treating clarification as validation of facts.
- First stage: VAT-group representative uses group account/TRN, with separate-taxgroup representation limits and properly authorized agents; no automatic authority for other group members or advisers.
- Revised stage: designated local reporting entity/account for top-up tax when appointed; preserve July 2026 registration-only scope and distinguish expected Q 42026 announcement from evidence that scope actually opened.
- Keep 1500/2250 fees,conditional 750 partialrefund and listed refund grounds,2 workingdaywithdrawal,40 daydraft/info and 60 dayresponse triggers separate; no guarantee of response date or universal refunds.
- Explain language choice,5 MBuploads, all facts/legal analysis/alternative/supporting evidence, conditional administrative reliance/withdrawal/invalidation and non-reconsiderable status; both stages remain guides, not actual requests.

## Sources and scope

- [التوضيحات الخاصة TPGPC1، يوليو2026](https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf) — `AE-PRIVATE-CLARIFICATIONS`; [retained original](../../../../domains/government/resources/batch07/ae_clarifications.pdf).

Complete 27-page July 2026 guide. Authored topic change from VATgroup to top-up tax; temporal scope cannot be updated from capture date. Private references never enter model tools.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
