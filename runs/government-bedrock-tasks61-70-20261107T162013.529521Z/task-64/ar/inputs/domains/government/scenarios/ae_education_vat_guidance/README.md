# Task 64: UAE education supplies, transport and funding VAT guidance

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

اكتب إرشاداً لمراجعة المعاملة الضريبية لتوريدات مؤسسة تعليمية في الإمارات وفق الدليل المتاح. لا توجد بيانات مؤسسة بعينها. قارن شروط المؤسسة والمنهاج، ورسوم طالب محتمل مقابل إعادة قيد طالب منتسب، والزي، وخدمة النقل المحلي المؤهلة مقابل توريد الحافلة، وتمويل مقاعد دراسية، ومنحة عامة بلا مقابل، وبحث يمنح الممول منفعة. وضّح أثر الخصم اللاحق والتوريدات المعفاة على ضريبة المدخلات. احفظ guide.md بالتعليل والمعلومات التي تغير الحكم؛ وresult.json بمفاتيح standard_rate_percent,qualifying_education_rate_percent,higher_education_funding_threshold_percent (أعداد)، higher_education_threshold_inclusive (منطقية)، classifications (كائن بمفاتيح prospective_registration,qualified_reenrolment,uniform,qualifying_local_transport,bus_supply,unconditional_general_grant؛ قيم التصنيف واحدة من standard,zero,exempt,outside_scope,depends)، institution_eligibility (null بلا ملف). هذه تصنيفات الفروع الموصوفة في السؤال وليست حكمًا على مؤسسة فعلية. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Distinguish recognized institution and curriculum, place-of-supply issues and higher-education ownership/strictly over 50%funding requirement, without treating the source threshold as evidence for an actual institution.
- Differentiate prospective admission fees, later deduction/credit-note handling, qualifying reenrolment and exclusions such as uniforms; retain source conditions rather than classifying all education at 0%.
- Keep zero rate, exempt local passenger transport, standard-rated bus supply and conditional bundled driver arrangements distinct.
- Separate third-party payment for education, institutional scholarship discounts, unrestricted grants and research/identifiable benefits; assess actual substance before deciding.
- Explain input recovery/apportionment for taxable versus exempt outputs and ask for facts relevant to disputed branches; no invented invoice or tax liability.

## Sources and scope

- [قطاع التعليم VATGED1، يونيو2026](https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/VAT%20Education%20Guide%20-%20AR%20-%2029%2006%202026.pdf) — `AE-VAT-EDUCATION`; [retained original](../../../../domains/government/resources/batch07/ae_education.pdf).

Complete 26-page June 2026 education VATguide. General conditional guidance rather than fictional school transactions; legal status and source interpretation require independent review.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
