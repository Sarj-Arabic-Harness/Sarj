# Task 67: Lebanon divorced and widowed civil-record reinstatement source audit

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

دقّق صفحة أقلام النفوس اللبنانية لإرشاد من تريد إعادة قيدها بعد الطلاق أو الترمل. قارن إعادة قيد المطلقة إلى والديها داخل المحافظة ذاتها، وإعادة القيد إلى محافظة أخرى، والفقرة التي تجمع المطلقة والأرملة بلا أولاد. ميّز ذلك من تسجيل الطلاق نفسه، وبيّن المستندات وتسلسل الإحالة واختلاف الرسوم وصياغة الزمن. لا توجد بيانات مواطنة. احفظ review.md وresult.json بمفاتيح same_governorate_stamp_count,same_governorate_stamp_lbp,same_governorate_total_lbp,other_governorate_listed_fee_lbp,combined_route_listed_fee_lbp,combined_route_listed_days (أعداد مستخرجة من الفقرات المحددة لا رسوم موحدة)، widow_specific_documents_fully_established (منطقية)، current_payable_fee,applicant_route (null إن لم يحسمهما الدليل). وثّق التعارضات ولا توحّد الرسوم أو تصلح المستندات الرسمية من عندك. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Distinguish divorce registration from same-governorate and cross-governorate parent-record reinstatement; do not invent an independent-record/children procedure absent from these sections.
- Preserve same-governorate request/signature certification and departmental approval versus cross-governorate record collection, referral, execution and old-record deletion notification; identify conditional original-location scope.
- Report two 1000 LBPstamps(total 2000),2000 LBPcross-governorate listing and 100000 LBPplusmukhtarstamp in the combined section separately; do not choose a current fee or silently harmonize sections.
- Flag widow-title versus divorce-specific document/process wording and ambiguous approval-dependent one-day estimate; no fabricated widow checklist or inference that an empty duration is zero.
- Provide case-specific questions and authority-verification points without claiming personal eligibility, a completed form or official action.

## Sources and scope

- [دوائر أقلام النفوس، جميع المعاملات](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4) — `LB-CIVIL-REGISTRY`; [retained original](../../../../domains/government/resources/batch07/lb_registry.html).

One complete DGCS multi-service page; overlapping reinstatement sections contain inconsistent fees and widow/divorce terminology. Review source defects explicitly; current fees/individual routing are not established.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
