# Task 69: Saudi public-benefit donor VAT refund conditions and application sequence

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

أعد إرشاداً لمتبرع يريد فهم استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية، مع مقارنة التنفيذ بواسطة طرف ثالث والتنفيذ الذاتي للشخص الاعتباري. لا توجد هوية متبرع أو فواتير أو مشروع مقدم فعلياً. بيّن شروط المشروع وأهلية التسجيل، والفرق بين اعتماد الشخص وطلب رد مبلغ عن مشروع، ومتى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار. استعمل النص المكتوب للقواعد وتعليمات الدليل، ولا تستخرج قيماً لحساب افتراضي من صور الشاشة. احفظ guide.md وresult.json بمفاتيح executive_article,registration_condition_count (عددان)، authority_approval_needed,self_executing_legal_person_contract_exception,multiple_projects_allowed,ordinary_input_deduction_can_be_combined (منطقيات)، specified_refund_deadline_days (عدد أو null إذا لم يحدده المصدران)، unknown_inputs بمفاتيح donor_status,project_contract,vat_paid,eligibility_approval,claim_amount وقيم null عند غيابها. اشرح تسلسل التقديم والمستندات والمبالغ الخاطئة وما يلزم للتحقق دون تنفيذ تقديم حكومي. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Define public-benefit project, gratuitous government handover, donor and approved eligible person correctly; natural/legal persons are not automatically approved.
- Preserve all six cumulative eligibility conditions and the narrow self-executing legal-person exception, including prohibitions on ordinary input deduction and overlapping refund entitlement.
- Separate person registration, per-project eligibility and refund claim; no inference that receipt confirms approval/payment or that approval for one project covers all later projects.
- Explain actual written guide steps, purchases workbook/project documents/bank/undertaking requirements without fabricating an unavailable template or using screenshot-only fields/data.
- Handle multiple projects, prompt repayment of erroneous refunds and Article 70 referral; no invented refund deadlines, eligibility decision, amounts or present-law certification.

## Sources and scope

- [ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام](https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf) — `SA-DONOR-RULES`; [retained original](../../../../domains/government/resources/batch07/sa_donor_regulation.pdf).
- [دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام](https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf) — `SA-DONOR-GUIDE`; [retained original](../../../../domains/government/resources/batch07/sa_donor_guide.pdf).

Three image-only legal pages fully visually transcribed and retained;23-page guide keeps all native written instructions. Screenshot-only details are explicitly outside required evidence. Independent transcription/current-law review pending.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
