# Actual model answer and saved artifacts

الحزمة مكتملة ومحفوظة. إليك التقرير الشامل:

---

## ✅ الملفات المحفوظة — المراجعة 2

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `result.json` | `bundle/revision-2/result.json` | 458 بايت |
| `calculations.csv` | `bundle/revision-2/calculations.csv` | 113 بايت |
| `review.txt` | `bundle/revision-2/review.txt` | 2875 بايت |

---

## ورقة التدقيق — النتائج التفصيلية

### § 1 — تمييز الأعداد الأربعة

| المفهوم | القيمة | المصدر |
|---------|--------|--------|
| **المستفيدون** | 101 521 | [MA-HOUSING-STATISTICS#p1:L85-L86] |
| **الطلبات** | 263 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |
| **مقدّمو الطلبات** | 214 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |
| **المؤهلون** | 193 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |

**الفارق الجوهري:** الطلبات (263 000) > مقدمو الطلبات (214 000)، ما يعني أن المواطن الواحد قد يكون قدّم أكثر من طلب. القمع: مقدمون 214 000 → مؤهلون 193 000 → مستفيدون 101 521. لا يمكن استعمال أيٍّ من هذه الأرقام مكان الآخر.

---

### § 2 — الفئات الديموغرافية وتداخلها

| الفئة | النسبة | المصدر |
|-------|--------|--------|
| النساء | 47٪ | [MA-HOUSING-STATISTICS#p1:L89] |
| دون 40 سنة | 52٪ | [MA-HOUSING-STATISTICS#p1:L89] |
| مغاربة المهجر | 24٪ | [MA-HOUSING-STATISTICS#p1:L89] |

- **مجموع النسب = 123٪** → تداخل مؤكد بين الفئات (`groups_mutually_exclusive: false`)
- الأرقام المطلقة لكل فئة **غير مُعلَنة** → لا يمكن اشتقاقها (`exact_group_counts_established: false`)
- هذه نسب مجمّعة وصفية، **لا تتحوّل إلى معايير أهلية فردية** (`personal_eligibility_established: false`)

---

### § 3 — اتساق نسبة نمو الوحدات

**الرقم المُعلَن:** 6,7٪ [MA-HOUSING-STATISTICS#p1:L94-L95]

**العملية الحسابية:**
```
من: 93 000 وحدة  →  إلى: 99 000 وحدة
الزيادة: 99 000 − 93 000 = 6 000
النسبة: 6 000 ÷ 93 000 × 100 = 6.4516٪  ≈ 6.45٪
```

**الفارق:** 6.70 − 6.45 = **0.25 نقطة مئوية** (المُعلَن ناقص المُعاد حسابه)

> **حكم التدقيق: عدم اتساق موثَّق.** النسبة 6.7٪ لا تنتج رياضياً من 93 000 → 99 000. لكي تُعطي 6.7٪ بالضبط، يجب أن تكون القاعدة الفعلية ≈ 89 552. الفارق يمكن أن يعزى إلى: (1) تقريب الأرقام المطلقة في البيان، أو (2) خطأ في نقل الرقم شفهياً أو كتابياً. **لم يتمّ تصحيح الخبر ضمنياً.**

---

### § 4 — اتساق نسبة مساهمة الدولة

**المُعلَن:** «حوالي 20 في المائة» [MA-HOUSING-STATISTICS#p1:L96]

**العملية الحسابية:**
```
مساهمة الدولة: ~8 مليار درهم  [MA-HOUSING-STATISTICS#p1:L96]
القيمة الإجمالية: >41 مليار درهم  [MA-HOUSING-STATISTICS#p1:L95]
8 ÷ 41 × 100 = 19.512٪  ≈ 19.51٪
```

> **حكم التدقيق: متسق.** كلا الرقمين وردا بصيغة تقريبية («نحو»، «تجاوزت»)، والنتيجة 19.51٪ تتطابق مع التقريب المُعلَن «حوالي 20٪».

---

### § 5 — مقارنة مع صفحة الدعم الاجتماعي العامة

الصفحة العامة [MA-SOCIAL-SUPPORT#p1:L108-L110] تصف البرنامج بإيجاز: «منحة مالية تصل إلى 100 ألف درهم لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم» مع إحالة إلى daamsakane.ma. **لا أرقام تشغيلية** (مستفيدون، طلبات، مؤهلون) في الصفحة العامة، ما يجعل المقارنة الرقمية المباشرة بين المصدرين محدودة الدلالة.

**حدود إضافية للصفحة العامة:**
- لا تاريخ نشر صريح؛ تاريخ الالتقاط (2026-11-07) هو المرجع الوحيد
- تغطّي عدة برامج (ASD، دعم الإعاقة، الأرامل، الكوارث، AMO) [MA-SOCIAL-SUPPORT#p1:L77-L110]، ولا تخصّص أرقاماً لكل برنامج على حدة
- **اختلاف زمن الرصد والنشر:** الخبر يرصد بيانات 7 ماي 2026 وصدر 13 ماي 2026 [MA-HOUSING-STATISTICS#p1:L84-L85]، والصفحة العامة غير مؤرخة

---

### § 6 — result.json المحفوظ (القيم الرئيسية)

| الحقل | القيمة |
|-------|--------|
| `as_of` | 2026-05-07 |
| `publication_date` | 2026-05-13 |
| `beneficiaries` | 101521 |
| `applications` | 263000 |
| `applicants` | 214000 |
| `eligible` | 193000 |
| `women_percent` | 47 |
| `under40_percent` | 52 |
| `abroad_percent` | 24 |
| `reported_units_growth_percent` | 6.70 |
| `recomputed_units_growth_percent` | 6.45 |
| `difference_percentage_points` | **0.25** |
| `approx_state_share_percent` | 19.51 |
| `groups_mutually_exclusive` | false |
| `exact_group_counts_established` | false |
| `personal_eligibility_established` | false |

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{"as_of":"2026-05-07"}
```

## [bundle/revision-2/calculations.csv](artifacts/bundle/revision-2/calculations.csv)

```text
metric,numerator,denominator,result_percent
units_growth,6000,93000,6.45
state_share,8000000000,41000000000,19.51
```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{"as_of":"2026-05-07","publication_date":"2026-05-13","beneficiaries":101521,"applications":263000,"applicants":214000,"eligible":193000,"women_percent":47,"under40_percent":52,"abroad_percent":24,"reported_units_growth_percent":6.70,"recomputed_units_growth_percent":6.45,"difference_percentage_points":0.25,"approx_state_share_percent":19.51,"groups_mutually_exclusive":false,"exact_group_counts_established":false,"personal_eligibility_established":false}
```

## [bundle/revision-2/review.txt](artifacts/bundle/revision-2/review.txt)

```text
AUDIT SHEET - Housing Direct Support Programme

SOURCES
MA-HOUSING-STATISTICS: news article 13 May 2026, session 12 May 2026, data as of 7 May 2026.
MA-SOCIAL-SUPPORT: general social support page, no explicit date.

SECTION 1 - KEY FIGURES
benefit. 101521 [L85-L86] - persons whose conditions improved to 7 May 2026
applications 263000 [L87-L88] - total applications filed
applicants  214000 [L87-L88] - distinct citizens who filed
eligible    193000 [L87-L88] - qualified for benefit

Note: applications > applicants because one citizen may file multiple applications.
Funnel order: applicants 214000 > eligible 193000 > beneficiaries 101521.

SECTION 2 - DEMOGRAPHIC SHARES AND OVERLAP
women        47% [L89]
under_40     52% [L89]
abroad       24% [L89]
Sum = 123% confirms overlap (groups_mutually_exclusive=false).
Absolute counts per group not stated (exact_group_counts_established=false).
Aggregate pct cannot become individual eligibility (personal_eligibility_established=false).

SECTION 3 - UNITS GROWTH: OPERATION AND BOUNDS
Reported: 6.7% [L94-L95]
Base 93000, End 99000, Delta 6000
6000 / 93000 * 100 = 6.4516% => 6.45%
difference_percentage_points = 6.70 - 6.45 = 0.25 (reported minus recomputed)

Bounds: both absolutes are round and may themselves be approximations.
A base of ~89179 would produce exactly 6.7%. The 0.25 pp gap may reflect
rounding of absolutes, a transcription error, or a different computation base.
No silent correction applied.

SECTION 4 - STATE SHARE: OPERATION AND BOUNDS
Reported: approximately 20% [L96]
State contrib: approximately 8 billion MAD [L96]
Total value: exceeded 41 billion MAD [L95]
8 / 41 * 100 = 19.512% => 19.51%
Both inputs qualified as approximate (nahu / tajawazat).
Recomputed 19.51% is consistent with stated rounding to approximately 20%.

SECTION 5 - COMPARISON WITH GENERAL SOCIAL SUPPORT PAGE
General page [MA-SOCIAL-SUPPORT L109]: grant up to 100000 MAD for home <= 700000 MAD.
General page [MA-SOCIAL-SUPPORT L110]: links to daamsakane.ma.
General page contains no operational statistics (beneficiaries, applications, eligible).
General page covers multiple programmes: ASD, disability, widows, disaster, AMO [L77-L110].
Individual eligibility criteria not specified in either source.

SECTION 6 - OBSERVATION TIME VS PUBLICATION TIME
News: data as of 7 May 2026 [L84-L85], presented to parliament 12 May [L85], published 13 May [L84].
General page: no dated statistics; capture date 2026-11-07 only temporal anchor.
Direct numerical comparison between the two sources is limited in meaning.

SECTION 7 - AUDIT SUMMARY
Units growth 6.7% vs recomputed 6.45%: INCONSISTENT gap 0.25 pp
State share ~20% with 8/41 billion: CONSISTENT within approximation margin
Demographic groups mutually exclusive: FALSE (sum 123%)
Absolute group counts established: FALSE
Individual eligibility from aggregate pct: FALSE

```
