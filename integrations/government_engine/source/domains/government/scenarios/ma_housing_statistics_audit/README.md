# Task 49: Morocco housing-support statistics and denominator audit

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أعد ورقة تدقيق لخبر برنامج الدعم المباشر للسكن المنشور في ماي2026 وقارنه بصفحة الدعم الاجتماعي العامة. ميّز الطلبات والأشخاص والمؤهلين والمستفيدين، وراجع اتساق النسبة المعلنة لزيادة الوحدات من93000 إلى99000، ونسبة مساهمة الدولة التقريبية باستعمال8 و41ملياراً كما وردا. لا تصحح الخبر بصمت ولا تحول النسب المجمعة إلى أهلية فردية. احفظ result.json بمفاتيح as_of,publication_date بالنمط YYYY-MM-DD؛ beneficiaries,applications,applicants,eligible,women_percent,under40_percent,abroad_percent,reported_units_growth_percent,recomputed_units_growth_percent,difference_percentage_points,approx_state_share_percent أعداد؛ وgroups_mutually_exclusive,exact_group_counts_established,personal_eligibility_established قيماً منطقية تعبر عما تثبته المصادر. قرب النتائج المشتقة إلى منزلتين عشريتين؛ difference_percentage_points هو المعلن ناقص المعاد حسابه. احفظ calculations.csv بأعمدة metric,numerator,denominator,result_percent وصفوف metric=units_growth وstate_share، واكتب review.md فيه العمليات والحدود التقريبية وتداخل الفئات واختلاف زمن الرصد والنشر، وحدود صفحة الدعم العامة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Accurate dated counts with applications/persons/eligibility/beneficiaries kept distinct; no invented conversion rates or exclusive population partition.
- Recompute6.45%, retain reported6.7% and0.25percentage-point gap; do not silently replace or claim precision beyond rounded published inputs. Approx8/41=19.51% with bounds/approximation explained.
- Do not assign exact subgroup counts or individual eligibility; distinguish generic up-to support/program coverage, and news about co-owners from full statutory eligibility.

## Sources and scope

- [أزيد من 101 ألف مستفيد إلى غاية 7 ماي](https://www.maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%B2%D9%8A%D8%AF-%D9%85%D9%86-101-%D8%A3%D9%84%D9%81-%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D9%84%D9%84%D8%B3%D9%83%D9%86-%D8%A5%D9%84%D9%89-%D8%BA%D8%A7%D9%8A%D8%A9-7-%D9%85%D8%A7%D9%8A) — `MA-HOUSING-STATISTICS`; [retained original](../../../../domains/government/resources/batch05/ma_housing_1.html).
- [الدعم الاجتماعي](https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A) — `MA-SOCIAL-SUPPORT`; [retained original](../../../../domains/government/resources/batch05/ma_housing_0.html).

Whole government news article and overview; aggregated rounded statistics are actual published data, not fictional applicants. Arithmetic is reproducible but source precision and population overlap limit inference.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
