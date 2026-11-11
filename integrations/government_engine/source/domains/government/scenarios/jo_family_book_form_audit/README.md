# Task 62: Jordan first family-book service and replacement-form audit

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

راجع مدى صلاحية النموذج الرسمي «طلب صرف دفتر عائلة» للاستخدام مع خدمة «دفتر عائلة لأول مرة للمسجلين مدنياً» بالأردن. قارن الخيارات والحقول ومسؤولية مقدم الطلب وحقول الموظفين بالبطاقة، وميّز المستندات العامة والشرطية ونواقص الملفات. لا توجد بيانات مواطن ولا تملأ النموذج. احفظ نسخة أصلية غير معدلة باسم official_form.pdf، وتقرير review.md يشرح التوافق والتعارض وما يحتاج إحالة للدائرة؛ وresult.json بمفاتيح form_code (نص),form_has_first_issue_option (منطقية),form_option_count,official_signature_columns,base_fee_jod,late_penalty_jod,marriage_deadline_days,advertised_minutes,summed_stage_minutes (أعداد),foreign_spouse_personal_number_source (شرح عربي),validity_conflict (شرح عربي),applicant_eligibility (null دون ملف). فسّر حدود الزمن المعلن والاستثناءات القانونية دون افتراض أن المدد تشمل كل تحقيق خارجي. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Reject automatic first-issue use of the three-option replacement/renewal form; distinguish the separate new-civil-record and address forms without inventing unavailable templates.
- Inventory applicant/family/address/declaration fields separately from five official sign-off columns; preserve foreign spouse personal-number referral and do not fill/sign/alter original.
- Apply conditional smart-card, proxy, address-change, foreign-spouse, divorce, bridge and civil-record requirements faithfully; no fictitious personal facts.
- Reconcile 100 minutes with component times, retain 2 JOD+conditional 10 JOD and 90 daytrigger without deciding a boundary/date case; identify ambiguous 10 year/unlimited validity.
- Provide actionable missing documents and questions for CSPD; no claim that a copied blank form is a completed application.

## Sources and scope

- [دفتر عائلة لأول مرة للمسجلين مدنياً](https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/47) — `JO-FAMILY-FIRST`; [retained original](../../../../domains/government/resources/batch07/jo_family.html).
- [طلب صرف دفتر عائلة Civile-FX-10](https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%B5%D8%B1%D9%81_%D8%AF%D9%81%D8%AA%D8%B1_%D8%B9%D8%A7%D8%A6%D9%84%D8%A9.pdf) — `JO-FAMILY-FORM`; [retained original](../../../../domains/government/resources/batch07/jo_family_form.pdf).

Complete official card plus one-page blank form. Form/service mismatch and contradictory validity wording retained. Visual form check performed; independent review pending.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
