# Task 66: Kuwait civil-defence volunteer form and eligibility audit

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

دقّق صفحة تسجيل متطوعي الدفاع المدني الكويتية قبل استخدامها لاستقبال طلبات حقيقية. افصل شروط الانضمام عن حقول البيانات والمرفقات والإقرار، وحدد الحقول ذات النجمة الظاهرة وخيارات الخبرة والتطوع واللغة وما لا تثبته واجهة العرض عن تحقق الخادم. لا نقدم بيانات متطوع ولا نرسل استمارة. احفظ review.md كتقرير فجوات وتعليمات تعبئة مشروطة، وresult.json بمفاتيح minimum_age,visible_starred_fields_count (عددان)، health_fit_required,military_employee_allowed,rehabilitation_exception_present (منطقيات)، visible_required_fields,field_sections,attachments,unverified_validation (قوائم/شروح عربية)، nationality_condition (null إذا لم تنص الصفحة عليه)، candidate_eligibility (null بلا ملف). قدّم مراجعة للحقول الحساسة ومتى تلزم فعلاً، ولا تستنتج وجوب كل حقل لمجرد ظهوره أو أن اختيار الفراغ يثبت قبول الطلب. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Apply exact displayed age/health/military/criminal-history rehabilitation conditions and distinguish absent nationality rule from permission for every nationality.
- Inventory the seven visible asterisk labels accurately, separating UI markers from verified backend requirements and unstarred fields; no invented format/file-size validators.
- Preserve conditional experience, type/field of volunteering, skills and speaking/writing options plus the two named attachments; do not assign values for a nonexistent volunteer.
- Separate consent/declaration, contact/address/work and sensitive-data purpose; identify missing validation/operational evidence without claiming live acceptance or submitting a form.

## Sources and scope

- [تسجيل تطوع، الإدارة العامة للدفاع المدني](https://www.moi.gov.kw/main/eservices/civildefence/volunteer) — `KW-CIVIL-VOLUNTEER`; [retained original](../../../../domains/government/resources/batch07/kw_volunteer.html).

Complete actual volunteer page including navigation and all visible form labels/options. Text-only interface audit, not a live portal validation or fabricated completed application.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
