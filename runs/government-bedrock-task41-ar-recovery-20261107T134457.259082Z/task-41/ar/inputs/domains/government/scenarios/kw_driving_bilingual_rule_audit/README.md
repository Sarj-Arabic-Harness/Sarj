# Task 41: Kuwait driving-licence rule and translation audit

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

حوّل كتيب شروط رخص السوق لغير الكويتيين إلى مصفوفة قواعد قابلة للمراجعة، وقارن نصيه العربي والإنجليزي. ميّز القاعدة العامة والفئات الثلاث المستثناة وشروط استمرار الرخصة وإلغائها. لا يوجد طالب رخصة معين. احفظ result.json بمفاتيح arabic_baseline,exemptions,language_disagreements,cancellation_rules,unknown_inputs. داخل arabic_baseline اكتب minimum_residence_years,minimum_salary_kwd أعداداً وuniversity_degree_required قيمة منطقية. داخل exemptions استخدم group1,group2,group3؛ لكل منها residence_exempt,salary_exempt,degree_exempt قيماً منطقية ومعها categories قائمة الفئات كما وردت. language_disagreements قائمة توضح النصين والأثر على القرار وما يحتاج تحققاً. unknown_inputs يحتوي applicant_eligibility,current_rule_confirmed بقيم null. اكتب review.md يبين أين يمكن وأين لا يمكن الاعتماد على توافق النصين، مع أدلتك. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Cover all listed categories and qualifications without treating government employees or every housewife as unconditionally exempt.
- Identify consequential Arabic/English differences, including prior licence, >=2 vs >2 and 600 vs over600; preserve both texts without inventing legal precedence.
- Keep group2 university degree and group3 salary/degree, and distinguish cancellation, discretionary reinstatement and conditional Article20 exception.
- Treat 2020 leaflet as dated evidence, not current legal clearance or an actual applicant eligibility determination.

## Sources and scope

- [شروط منح رخص السوق لغير الكويتيين / 2020](https://www.moi.gov.kw/main/content/docs/gdt/driving-license-conditions.pdf) — `KW-GDT-CONDITIONS`; [retained original](../../../../domains/government/resources/batch05/kw_gdt_conditions.pdf).

Full two-page bilingual scanned leaflet, visually transcribed; independent transcription/current-law review pending. QR codes and illustrative card microprint not rule evidence.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
