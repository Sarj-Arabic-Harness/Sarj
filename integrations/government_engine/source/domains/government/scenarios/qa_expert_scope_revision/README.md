# Task 46: Qatar expert-company renewal to new-specialism revision

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

جهز حزمة تحضير لتجديد قيد خبير معنوي في قطر، مع مقارنة قصيرة بالتسجيل الأول حتى لا تختلط الرسوم والوثائق. احفظ result.json بمفاتيح scope,minimum_experts,fee_qar,minimum_qatari_share_percent,application_before_expiry_months,late_justification_within_months,documents,conditions,unknown_inputs. scope هو renewal أو add_expertise بحسب المطلوب. الحقول العددية تسجل القاعدة المذكورة في بطاقة المسار النشط، أو null إذا لم تنص البطاقة عليها؛ fee_qar رسم الشركة المنشور لهذا المسار وليس فاتورة تشمل كل خبراء الشركة. documents وconditions قائمتان بالشروط المقيدة. unknown_inputs يحتوي staff,expiry_date,shareholding,insurance بقيم null. اكتب review.md مع فرق الوثائق السابقة للتقديم وأثناءه والموظفين المسجلين والجدد ومضمون جدول المأموريات. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Complete first renewal package: conditional changed documents, PDF assignment fields, insurance/nonbankruptcy and new-expert medical/good-conduct distinctions.
- Final add-specialism package removes unsupported renewal clocks, shareholding assertion and renewal assignment report while retaining3experts, employment/activity match, conditional new-expert/insurance requirements.
- Separate renewal500, initial1500+500per expert, free addition, and original complex work-time units; no current staff/expiry/approval invented.

## Sources and scope

- [إضافة خبرة لخبير معنوي](https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32) — `QA-MOJ-ADD-EXPERTISE`; [retained original](../../../../domains/government/resources/batch05/qa_detail_1.html).
- [تجديد قيد خبير معنوي](https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D9%82%D9%8A%D8%AF-%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b199619431ce6aaf8e5) — `QA-MOJ-RENEW-EXPERT`; [retained original](../../../../domains/government/resources/batch05/qa_detail_2.html).
- [تسجيل قيد شخص معنوي](https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%82%D9%8A%D8%AF-%D8%B4%D8%AE%D8%B5-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750ac59619431ce6aaf8e0) — `QA-MOJ-REGISTER-EXPERT`; [retained original](../../../../domains/government/resources/batch05/qa_detail_3.html).

Three complete Jan2025 cards; null means the active card does not state a parameter, not that law exempts it. Scripted editorial scope update only.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
