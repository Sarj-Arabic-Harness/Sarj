# Task 50: Qatar school annex building-to-land revision

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أعد حزمة تحضير لضم مبنى مجاور لمنشأة تعليمية خاصة، وميّزها عن بناء فصول إضافية في خدمة توسعة المبنى. احفظ result.json بمفاتيح scope,service_fee_qar,conditional_renewal_fee_qar,civil_defence_certificate_listed,duration,submission_documents,in_process_documents,conditions,unknown_inputs. scope هو building أو land حسب النطاق. حقلا الرسوم أعداد، civil_defence_certificate_listed يعني أن البطاقة النشطة تسرد هذه الشهادة صراحة، وليس حكماً بإعفاء قانوني. duration يحتوي work_months,days عدديْن كما طبع المصدر دون تحويل الشهر إلى أيام. قوائم الوثائق تميز عند تقديم الطلب وأثناء الخدمة، وconditions قائمة القيود. unknown_inputs يحتوي school,license_expiry,inspection_valid,approvals بقيم null. اكتب review.md يبين اختلاف القنوات والمدة عن التوسعة، والفرق بين الخدمة المجانية والتجديد المشروط. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- First-stage building packet includes all five in-process items, notably Civil Defence; separates initial request, valid inspection and conditional renewal3000 from free service.
- Final land packet retains four listed items and removes unsupported Civil Defence assertion without legal exemption claim; flags land-title/building-description mismatch.
- Preserve original5work-months+13days versus extension19work-days, digital-incomplete versus traditional channels, maps/letter distinction and all unknown actual approvals.

## Sources and scope

- [توسعة مبنى لمنشأة تعليمية خاصة](https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434) — `QA-SCHOOL-EXTENSION`; [retained original](../../../../domains/government/resources/batch05/qa_detail_5.html).
- [ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة](https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686) — `QA-SCHOOL-LAND`; [retained original](../../../../domains/government/resources/batch05/qa_detail_6.html).
- [ضم مبنى مجاور لمنشأة تعليمية خاصة](https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404) — `QA-SCHOOL-BUILDING`; [retained original](../../../../domains/government/resources/batch05/qa_detail_7.html).

Complete public Sharek cards. Separate narrow annex procedure from deferred Task21 private-school licensing qualification; does not resolve inaccessible licensing rules.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
