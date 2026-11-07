# Task 68: Qatar Kawader registration, reactivation and nomination lifecycle

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

أعد حزمة إرشاد للتسجيل لأول مرة في منصة كوادر القطرية وصولاً إلى الترشح لوظيفة، مع بيان ما يختلف إذا كان الحساب معطلاً أو أريد سحب ترشح. لا توجد بيانات باحث عن عمل. احفظ review.md، وresult.json بمفاتيح scope (registration أو reactivation),registration_min_age,registration_max_age,maximum_nominations (أعداد)، application_documents_listed,cancellation_reason_required (منطقيات)، unknown_inputs كائن بمفاتيح individual_eligibility,account_status,current_nominations,disabling_reason وقيم null بلا بيانات. احفظ workflow.json بمفتاح nodes، قائمة عقد لكل منها id فريد وactor وaction بنصوص وrequires قائمة معرفات الاعتماد وstatus=planned. حافظ على الفروع المشروطة، ولا تجعل كل المستندات واجبة على الجميع. أتم أول حزمة كاملة للنطاق المطلوب؛ إذا ورد تعديل لاحق فاحفظ مراجعة كاملة تحافظ على المجهولات والقواعد التي لم تتغير. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Correctly separate registration, nomination, cancellation of a nomination and account reactivation; no conflation with job placement or account deletion.
- Preserve 18–60 and Qatari/Qatari-mother eligibility, pension/study/scholarship limits and conditional identity/equivalency/disability/national-service/previous-employment documents.
- Require active account, matched CV and maximum 5 nominations for applying; cancellation needs reasons despite no listed documents. Avoid invented processing times from mislabelled contact text.
- First saved complete packet must address registration; revised packet must pivot to diagnosis/remedy/reactivation before applying, preserving unknown inputs and invariant limits.
- Graph dependencies must be meaningful and conditional, not a serial requirement to complete all possible remedies; every node remains planned and no actual government action is claimed.

## Sources and scope

- [التسجيل في منصة كوادر للباحث عن عمل](https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%81%D9%8A-%D9%85%D9%86%D8%B5%D8%A9-%D9%83%D9%88%D8%A7%D8%AF%D8%B1-%D9%84%D9%84%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cb2d1b763781e70e3f7) — `QA-KAWADER-REGISTER`; [retained original](../../../../domains/government/resources/batch07/qa_kawader_register.html).
- [الترشح لوظيفة حكومية](https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb1d1b763781e70e3f5) — `QA-KAWADER-APPLY`; [retained original](../../../../domains/government/resources/batch07/qa_kawader_apply.html).
- [إلغاء الترشح لوظيفة حكومية](https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%B4%D8%AD-%D9%84%D9%88%D8%B8%D9%8A%D9%81%D8%A9-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/67713cb79619431ce6aaceac) — `QA-KAWADER-CANCEL`; [retained original](../../../../domains/government/resources/batch07/qa_kawader_cancel.html).
- [إعادة تفعيل حساب باحث عن عمل](https://www.sharek.gov.qa/articles/civil-service-and-government-development-bureau/%D8%A5%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D9%81%D8%B9%D9%8A%D9%84-%D8%AD%D8%B3%D8%A7%D8%A8-%D8%A8%D8%A7%D8%AD%D8%AB-%D8%B9%D9%86-%D8%B9%D9%85%D9%84/67713cae9619431ce6aacea6) — `QA-KAWADER-REACTIVATE`; [retained original](../../../../domains/government/resources/batch07/qa_kawader_reactivate.html).

Four complete service cards. Authored editorial shift from new registration to reactivation; no fabricated applicant or real account event. Graph correctness is semantically reviewed.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
