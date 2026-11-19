# Task 56: Qatar overseas-treatment companion and reimbursement boundaries

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

جهّز حزمة تعليمات لتبديل مرافق مريض يتلقى العلاج بالخارج على نفقة الدولة، ثم ضع قائمة منفصلة لتحضير طلب تعويض النفقات عند انتهاء العلاج والعودة. قارن هذا الطلب بإضافة مرافق وبالمرافقة الطبية عند العودة كي لا تختلط الخدمات. لا توجد بيانات مريض أو مرافق أو فواتير. احفظ result.json بمفاتيح scope,service_fee_qar,published_days,published_extra_minutes,valid_treatment_approval_required,medical_report_listed,published_min_age,published_max_age,published_chronic_medication_months,requirements,reimbursement,escort_note,unknown_inputs. scope هو replacement أو addition. انقل الأيام كما عرضتها البطاقة، واجمع الساعات والدقائق في published_extra_minutes فقط دون تحويل الأيام إلى ساعات. الحقول published_* الخاصة بالعمر/الدواء null إذا لم تنشرها بطاقة النطاق المختار؛ هذا لا يثبت إعفاءً. reimbursement يحتوي after_treatment_end,after_return,diplomatic_invoice_attestation_required قيماً منطقية وpublished_days,published_extra_minutes,fee_qar أعداداً وdocuments قائمة. unknown_inputs يحتوي patient_identity,companion_identity,age,relationship,health,approval,expense_records بقيم null. وثّق الحدود والأدلة في review.md. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- First stage preserves replacement-specific relationship, age18–65, health and two-month medication requirements; these are not patient facts.
- Revise to addition with medical report, passport and valid approval; absence of age/medicine rules in that card is not a legal exemption.
- Keep reimbursement separate and unchanged: treatment ended/return, original tickets and treatment invoices, diplomatic attestation, travel movements, passports and patient/authorized-representative IBAN.
- Separate medical escort from ordinary companion services and preserve the actual title/description discrepancy instead of selecting the description as an official correction.
- Normalize only one hour20minutes to80minutes; preserve day component and distinct2/18/28 service estimates, with unknown actual eligibility and expenses.

## Sources and scope

- [طلب تعويض نفقات علاج في الخارج](https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D8%AA%D8%B9%D9%88%D9%8A%D8%B6-%D9%86%D9%81%D9%82%D8%A7%D8%AA-%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae49619431ce6aafa51) — `QA-OVERSEAS-REIMBURSE`; [retained original](../../../../domains/government/resources/batch06/qa_health_5.html).
- [طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج](https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D9%85%D8%B1%D8%A7%D9%81%D9%82%D8%A9-%D8%B7%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86%D8%AF-%D8%A7%D9%84%D8%B9%D9%88%D8%AF%D8%A9-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae8d1b763781e710f4f) — `QA-MEDICAL-ESCORT`; [retained original](../../../../domains/government/resources/batch06/qa_health_6.html).
- [تبديل مرافق للمريض الذي يتلقى العلاج في الخارج](https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af1d1b763781e710f52) — `QA-REPLACE-COMPANION`; [retained original](../../../../domains/government/resources/batch06/qa_health_7.html).
- [إضافة مرافق لمريض يتلقى العلاج في الخارج](https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56) — `QA-ADD-COMPANION`; [retained original](../../../../domains/government/resources/batch06/qa_health_8.html).

Four complete public cards; no actual patient or expenses. Scope revision is an editorial input. Medical-escort title/description conflict remains explicit.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
