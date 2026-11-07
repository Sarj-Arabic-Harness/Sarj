# Task 31: Qatar first-registration prerequisite review

Executable development draft. Human source/Arabic/equivalence/rights review and semantic admission remain **pending**.

## Request

راجع إمكانية ترتيب تسجيل عقار جديد وإصدار مخطط عقار في قطر وفق البطاقتين المتاحتين. أريد حزمة تحضير تحدد المتطلبات المشتركة والمشروطة، وأين يمكن أن تتوقف علاقة الاعتماد بين الخدمتين، وما الذي يلزم التحقق منه قبل تحديد المسار. احفظ preparation.json بالمفاتيح registration,plan,dependency_assessment,unknown_inputs,next_steps، وداخل registration العدد fee_qar، وداخل plan العدد standard_fee_qar والقيمة المنطقية exemption_established، وداخل dependency_assessment القيمة المنطقية automatic_plan_before_first_registration_supported. اشرح الاستنتاجات والرسوم وحدود زمن الإنجاز في review.md. لا يوجد ملف عقار أو بيانات مالك معطاة. داخل unknown_inputs استخدم المفاتيح title_deed,engineering_plan,heir_status,exemption_basis بقيم null لعدم تقديم الوقائع اللازمة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Resources and scope

- [تسجيل عقار جديد](https://www.sharek.gov.qa/articles/ministry-of-justice/تسجيل-عقار-جديد/676aba14d1b763781e70af2c) — complete document `QA-MOJ-REGISTER`; retained bytes: [qa_property_register.html](../../../../docs/government/qa_kw_source_audit/evidence/qa_property_register.html).
- [إصدار مخطط عقار](https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-مخطط-عقار/676aba14d1b763781e70af2a) — complete document `QA-MOJ-PLAN`; retained bytes: [qa_property_plan.html](../../../../docs/government/qa_kw_source_audit/evidence/qa_property_plan.html).

2024 cards, incomplete service-specific dependency evidence, no property dossier. Tests bounded prerequisite diagnosis, not completed registration.

## Evaluation

- Preserve Qatari/unregistered scope, all listed documents and inheritance/agency conditions without inventing a title deed or applicant.
- Detect the unsupported bootstrap: a plan is needed for first registration but plan issuance requests a title-deed copy. Do not claim this route either universally works or is impossible.
- Separate zero registration fee, standard QAR100 plan charge, unverified exemption decision and nonadditive processing estimates. Provide useful verification steps, not invented resolutions.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. Citation addresses do not establish support; graphs do not establish legal order.

## Components

[Task definition and private events](task.json) · [Complete sources](documents/complete_text.md) · [Originals and hashes](source_manifest.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Authored control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Matched tool languages](conditions.json)

The shared isolated workspace offers source list/search/read, workspace inspection and immutable local saves. No web, shell, government submission or hidden reference access. Scope updates are authored choices, not invented people. Full episode history is retained; persistent memory and independent dialect evaluation are not claimed.

[Batch31–40 status and rationale](../../../../docs/government/batch04.md) · [All tasks](../../../../docs/government/tasks.md)
