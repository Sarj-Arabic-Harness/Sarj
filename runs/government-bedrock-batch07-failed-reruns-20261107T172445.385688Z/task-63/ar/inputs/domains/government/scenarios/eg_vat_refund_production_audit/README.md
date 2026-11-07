# Task 63: Egypt VAT-refund production equation and export-allocation audit

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

دقّق المثال المنشور في دليل مصلحة الضرائب المصرية لرد ضريبة القيمة المضافة بشأن الخامات ومواد التعبئة والتغليف. أعد بناء معادلة الإنتاج من أرقام المثال الفعلية فقط، وافصل القيم عن الضرائب ومخزون أول المدة عن آخرها. راجع دور نسبة التصدير المذكورة وهل مبلغ الحل المنشور يكفي وحده لإثبات حق رد فعلي. احفظ calculations.csv بأعمدة item,value,tax وصفوف item=opening,purchases,closing,production، وresult.json بمفاتيح guide_edition_year,export_sales_percent,printed_possible_refund,computed_production_tax,conditional_export_allocation (أعداد؛ قرب التخصيص الشرطي إلى منزلتين)، entitlement_confirmed (null إن لم يثبت)، وأعد review.md يشرح كل عملية، البنود المستبعدة من هذا المثال، تقريب الضرائب المنشورة، مستندات الرد والقيود اللازمة. conditional_export_allocation هو حاصل ضرب الضريبة المحسوبة في نسبة التصدير المنشورة للمقارنة الحسابية فقط، وليس قرار استحقاق أو تصحيحاً صامتاً للحل الرسمي. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Reconstruct opening/closing raw materials and packaging only, purchases and production values from actual published numbers; no invented applicant or inclusion of unrelated stock categories.
- Reconcile printed tax amounts and 117172434 solution, distinguish published rounding from recomputation and do not impose an assumed uniform purchase rate.
- Use 12%only for the explicitly requested conditional comparison 14060692.08; flag the unexplained published-solution allocation boundary without rewriting the source or asserting entitlement.
- Explain source production/accountant/stock proof and distinguish export-refund documents from the over-six-period credit-stock branch/form 15; no invented complete compliance or present-law guarantee.

## Sources and scope

- [دليل القواعد والتعليمات الخاصة برد الضريبة على القيمة المضافة، الإصدار الأول2021](https://eta.gov.eg/sites/default/files/2022-03/rad-daryba-2021.pdf) — `EG-VAT-REFUND`; [retained original](../../../../domains/government/resources/batch07/eg_refund.pdf).

Complete 31-page official 2021 guide; actual published worked example and solution. Arithmetic/entitlement distinction is central. Original physicalpages 13–14 visually checked; independent full extraction/semantic review pending.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
