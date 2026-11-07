# Task 61: Morocco social-support routes and dated benefit claims

Executable development draft; independent source, Arabic/tool-equivalence, rights and semantic review pending.

## Request

أعد جواباً إرشادياً مقارناً عن الدعم الاجتماعي المباشر بالمغرب: ماذا تفعل الأسرة قبل طلب الاستفادة، وكيف نفرّق إعانة الأسرة والأطفال والأيتام وبين التأمين الصحي ودعم السكن؟ وازن صفحة البرامج العامة وخبري الزيادة والأرامل. لا توجد بيانات أسرة. فسّر زمن كل خبر وما الذي يثبته وما لا يثبته عن الاستحقاق والمبالغ الحالية، وبيّن أي صياغة ملتبسة بدلاً من إصلاحها بصمت. احفظ guide.md بالشرح وأسئلة الاستكمال، وresult.json بمفاتيح increase_news_date (YYYY-MM-DD), announced_start_month (YYYY-MM), school_or_under 6_first 3_mad,non_school_child_mad,father_orphan_first 3_mad,minimum_household_mad (أعداد تمثل القيم المعلنة في خبر الزيادة فقط)، reported_widows, widows_news_date, individual_entitlement,current_rate_verified (آخر قيمتين null عند عدم ثبوت الحالة الفردية أو استمرار الأسعار اليوم). لا تحوّل هذه الحقول إلى حاسبة تلقائية للأسر؛ فسّر شروط كل قيمة في الشرح. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات.

## Why this task

- Distinguish individual RNP identifier, household RSU score, eligibility decision and actual benefit; do not turn the overview into universal detailed eligibility or invent score thresholds.
- Keep household support, child benefits, institutional orphan aid, AMO and housing separate; no automatic cumulative entitlement or invented complete application list.
- Resolve relative November wording using the 2025 publication/report dates, preserve announced rates and their limited child-count/age/schooling scope, and explicitly flag the orphan AND wording without silently rewriting it.
- Treat 390000 widows and 3.9 millionhouseholds as dated aggregate claims; explain the difference from the earlier over 4 million report without inventing attrition or reconciling it as personal eligibility.
- Provide decision-useful missing inputs and uncertainty about current rules; later sidebar news/capture dates do not amend the 2025 announcement.

## Sources and scope

- [الدعم الاجتماعي](https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A) — `MA-SOCIAL`; [retained original](../../../../domains/government/resources/batch07/ma_social.html).
- [الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر](https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A) — `MA-ASD-INCREASE`; [retained original](../../../../domains/government/resources/batch07/ma_increase.html).
- [استفادة390ألف أرملة من برنامج الدعم الاجتماعي المباشر](https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1) — `MA-ASD-WIDOWS`; [retained original](../../../../domains/government/resources/batch07/ma_widows.html).

Three complete official overview/news pages, not a consolidated benefits law. Date and category reconciliation is required; no real household, current eligibility decision or inferred threshold.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Tools list, search and read complete retained documents and save real local immutable files. They do not access private answers or make government submissions. Evidence addresses are mechanical; the model chooses supporting ranges. All conversations remain within an episode; persistent memory is not claimed. Saving guidance does not make it a completed government application.

[Batch61–70](../../../../docs/government/batch07.md) · [All tasks](../../../../docs/government/tasks.md)
