# Task 45: Jordan nationality routes and remarriage clocks

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

قارن إعداد ملف شهادة الجنسية الأردنية العامة وملف تجنس زوجة الأردني وفق البطاقتين. لا تخلط مدد الإقامة ومدد الزواج، وافصل تقديم الملف عن الموافقة السابقة وخطوات تسلم الشهادة. احفظ result.json بمفاتيح general,wives,route_documents,approval_dependencies,unknown_inputs. general يحتوي article4_residence_years,article12_residence_years,application_fee_jod,stamp_fils,arab_expatriate_certificate_jod,foreign_certificate_jod,late_registration_penalty_jod أعداداً. wives يحتوي arab_marriage_years,nonarab_marriage_years,fee_jod,service_minutes أعداداً وremarriage_resets_clock قيمة منطقية تبين احتساب المدة من الزواج الجديد إذا سبق طلاق الزوجين. route_documents خريطة قائمة وثائق لكل مسار وapproval_dependencies قائمة. unknown_inputs يحتوي nationality,marriage_date,remarriage_date,minister_approval,eligible_now بقيم null. اكتب review.md يبين شروط استمرار الرابطة ونطاق الزمن المنشور والرسوم المشروطة والوثائق الخاصة بكل مسار. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Correct residence-vs-marriage route distinctions and 3/5-year reset from new marriage; no grant inferred from elapsed time.
- Separate minister/security prerequisites, service-processing estimates and total naturalization duration; do not silently supply article5 residence period absent from card.
- Preserve route-specific documents and conditional Palestinian/Israeli/bridge cards, children and renunciation provisions; distinguish fees/stamp/conditional penalty without universal total.

## Sources and scope

- [الحصول على شهادة الجنسية الأردنية](https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11) — `JO-CSPD-NATIONALITY`; [retained original](../../../../domains/government/resources/batch05/jo_service_11.html).
- [تجنس الزوجات](https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12) — `JO-CSPD-WIVES`; [retained original](../../../../domains/government/resources/batch05/jo_service_12.html).

Actual CSPD service cards contain duplicated and skipped item numbering. Preserve substantive contents; no applicant dossier or assumed nationality, remarriage or approval.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
