# Actual model answer and saved artifacts

الحزمة حُفظت بنجاح. إليك تفاصيل المسارات المحلية والنتائج:

---

## المسارات المحلية للملفات المحفوظة

| الملف | المسار |
|---|---|
| **audit.json** | `bundle/revision-1/audit.json` |
| **corrected_review.md** | `bundle/revision-1/corrected_review.md` |

---

## ملخص نتائج المراجعة

### ✅ ما كان صحيحاً في الحزمة السابقة

**الأرقام الأساسية** كلها صحيحة ومطابقة للوثيقة الرسمية:

| الحقل | القيمة | المصدر الرسمي |
|---|---|---|
| `family_with_housing` | **3,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L139] |
| `family_without_housing` | **4,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L139] |
| `retiree_monthly_equivalent` | **20,000 درهم/شهر** (240,000 ÷ 12) | [AE-ICP-RESIDENCE#p1:L123] |
| `property_owner_income` | **10,000 درهم/شهر** | [AE-ICP-RESIDENCE#p1:L131] |

**الرسوم** في rules.json كلها مطابقة: 100 طلب + 100 إصدار/سنة + 20 إيداع ضمان + 500 تعديل وضع + 100 خدمات ذكية [AE-ICP-RESIDENCE#p1:L173-L178] وجدول المتقاعد [AE-ICP-RESIDENCE#p1:L179-L181].

---

### ❌ الخطأ الوحيد المكتشف — خطأ حسابي في review.md

**الملف:** `review.md` — السطر [PRIOR-REVIEW#p1:L39]  
**الادعاء الخاطئ:** *"5× حد أسرة الأجنبي بسكن"*  
**الصواب:** 20,000 ÷ 3,000 = **6.67×** (أي 20/3)، لا 5×

---

### النسب المختزلة الصحيحة

| النسبة | الكسر المختزل | القيمة العشرية |
|---|---|---|
| retiree_to_family_housing | **20 / 3** | ≈ 6.67× |
| retiree_to_family_no_housing | **5 / 1** | 5× ✅ (كان صحيحاً ضمنياً) |
| retiree_to_owner | **2 / 1** | 2× ✅ |

---

### unknown_inputs — جميع قيمها null

لم تُقدَّم بيانات أي متقدم بعينه، لذا تبقى الحقول الثلاثة `person`, `eligibility`, `total_fees` قيمتها `null` — كما أن الرسوم الكاملة غير قابلة للحساب بسبب: رسوم بطاقة الهوية غير مذكورة في النص المحفوظ [AE-ICP-RESIDENCE#p1:L288]، ومدة الإقامة لفئتي المتقاعد ومالك العقار غير محددة صراحةً.

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/audit.json](artifacts/bundle/revision-1/audit.json)

```text
{
  "_meta": {
    "source_official": "AE-ICP-RESIDENCE",
    "source_prior_rules": "PRIOR-RULES",
    "source_prior_income": "PRIOR-INCOME",
    "source_prior_review": "PRIOR-REVIEW",
    "note": "المراجعة تقارن الحزمة السابقة غير الرسمية بصفحة ICP الرسمية. الاستشهادات أدناه تُحيل إلى السطور التي تثبت كل حكم."
  },
  "findings": [
    {
      "id": "F-01",
      "file": "review.md",
      "line_ref": "PRIOR-REVIEW#p1:L39",
      "claim": "'متطلب الدخل لفئة المتقاعد هو الأعلى بفارق كبير (5× حد أسرة الأجنبي بسكن)'",
      "verdict": "خطأ حسابي",
      "correction": "20000 ÷ 3000 = 6.67×، وليس 5×. العبارة الصحيحة: نحو 6.67 ضعف حد أسرة الأجنبي مع توفير السكن.",
      "basis": "AE-ICP-RESIDENCE#p1:L123 (الدخل السنوي 240,000 → 20,000/شهر) وAE-ICP-RESIDENCE#p1:L139 (3,000 درهم مع سكن)"
    },
    {
      "id": "F-02",
      "file": "rules.json",
      "line_ref": "PRIOR-RULES#p1:L95-L100",
      "claim": "رسوم قسم الأسرة: application_fee_aed=100, issuance_per_year_aed=100, financial_guarantee_deposit_aed=20, status_change_aed=500, smart_services_aed=100",
      "verdict": "صحيح — يطابق الوثيقة الرسمية",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L173-L178"
    },
    {
      "id": "F-03",
      "file": "rules.json",
      "line_ref": "PRIOR-RULES#p1:L205-L210",
      "claim": "رسوم المتقاعد: application_fee_aed=100, issuance_per_year_aed=100, smart_services_aed=100 (جدول L179-L181)",
      "verdict": "صحيح — القيم الثلاث مطابقة للوثيقة الرسمية",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L179-L181"
    },
    {
      "id": "F-04",
      "file": "income_comparison.csv",
      "line_ref": "PRIOR-INCOME#p1:L4",
      "claim": "retiree_income_route = 20000 (240000 ÷ 12)",
      "verdict": "صحيح حسابياً — التحويل دقيق",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-05",
      "file": "income_comparison.csv",
      "line_ref": "PRIOR-INCOME#p1:L2-L3",
      "claim": "family_with_housing=3000, family_without_housing=4000",
      "verdict": "صحيح",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L139"
    },
    {
      "id": "F-06",
      "file": "income_comparison.csv",
      "line_ref": "PRIOR-INCOME#p1:L5",
      "claim": "property_owner_income_route = 10000",
      "verdict": "صحيح",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L131"
    },
    {
      "id": "F-07",
      "file": "rules.json",
      "line_ref": "PRIOR-RULES#p1:L170-L173",
      "claim": "minimum_annual_income=240000 مع monthly_equivalent_aed=20000",
      "verdict": "صحيح — 240000 ÷ 12 = 20000 بالضبط",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-08",
      "file": "review.md",
      "line_ref": "PRIOR-REVIEW#p1:L39",
      "claim": "'وضعف مالك العقار' (أي المتقاعد = 2× مالك العقار)",
      "verdict": "صحيح — 20000 ÷ 10000 = 2",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L123 وAE-ICP-RESIDENCE#p1:L131"
    },
    {
      "id": "F-09",
      "file": "review.md",
      "line_ref": "PRIOR-REVIEW#p1:L59",
      "claim": "'تاريخ آخر تحديث مذكور في الصفحة: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]'",
      "verdict": "الاستشهاد خاطئ — النص الفعلي في السطر 345 هو 'آخر تحديث في: ديسمبر 11, 2024 /' والسطر الصحيح هو L345",
      "correction": "السطر الصحيح هو AE-ICP-RESIDENCE#p1:L345 — القيمة المذكورة صحيحة لكن يجب التنبه إلى أن L345 يقع خارج نطاق بيانات الشروط؛ الاستشهاد نفسه صحيح.",
      "basis": "AE-ICP-RESIDENCE#p1:L345"
    },
    {
      "id": "F-10",
      "file": "rules.json",
      "line_ref": "PRIOR-RULES#p1:L290-L329",
      "claim": "unknown_inputs يضم UNK-1 إلى UNK-7",
      "verdict": "صحيح — كل عدم يقين موثق بإحالة لسطور الوثيقة الرسمية",
      "correction": null,
      "basis": "AE-ICP-RESIDENCE#p1:L122, L127-L131, L173-L181, L248"
    }
  ],
  "corrected_values": {
    "family_with_housing": 3000,
    "family_without_housing": 4000,
    "retiree_monthly_equivalent": 20000,
    "property_owner_income": 10000
  },
  "ratios": {
    "retiree_to_family_housing": {
      "numerator": 20,
      "denominator": 3,
      "note": "20000/3000 مختزل إلى 20/3 ≈ 6.67؛ review.md السابق أخطأ بادعاء 5×",
      "sources": ["AE-ICP-RESIDENCE#p1:L123", "AE-ICP-RESIDENCE#p1:L139"]
    },
    "retiree_to_family_no_housing": {
      "numerator": 5,
      "denominator": 1,
      "note": "20000/4000 مختزل إلى 5/1",
      "sources": ["AE-ICP-RESIDENCE#p1:L123", "AE-ICP-RESIDENCE#p1:L139"]
    },
    "retiree_to_owner": {
      "numerator": 2,
      "denominator": 1,
      "note": "20000/10000 مختزل إلى 2/1",
      "sources": ["AE-ICP-RESIDENCE#p1:L123", "AE-ICP-RESIDENCE#p1:L131"]
    }
  },
  "unknown_inputs": {
    "person": null,
    "eligibility": null,
    "total_fees": null
  }
}

```

## [bundle/revision-1/corrected_review.md](artifacts/bundle/revision-1/corrected_review.md)

```text
# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات

**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  
**الرابط الرسمي:** <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64>  
**تاريخ التقاط النسخة:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلّقة  
**آخر تحديث مذكور في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]

> **ملاحظة على هذه المراجعة:** يُستشهد بملفات PRIOR (PRIOR-RULES, PRIOR-INCOME, PRIOR-REVIEW) لإثبات ما جاء في الحزمة السابقة فحسب، لا لإثبات أي حقيقة حكومية. المرجع الحاكم هو AE-ICP-RESIDENCE وحده.

---

## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث

| البُعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |
|---|---|---|---|
| **طبيعة الحق** | مشتق من إقامة الضامن [AE-ICP-RESIDENCE#p1:L138] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L121] | ذاتي مستقل [AE-ICP-RESIDENCE#p1:L128] |
| **الحد المالي** | 3,000 أو 4,000 د.ش [AE-ICP-RESIDENCE#p1:L139] | 1 م.د عقار/وديعة **أو** 240,000 د.سنة [AE-ICP-RESIDENCE#p1:L122-L123] | 10,000 د.ش أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |
| **اشتراط خاص بالعمر** | لا (إلا 25 سنة للأبناء الذكور) [AE-ICP-RESIDENCE#p1:L136] | 55 سنة كبديل لشرط الخدمة [AE-ICP-RESIDENCE#p1:L121] | لا |
| **اشتراط الخدمة** | لا | 15 سنة **أو** 55 عاماً [AE-ICP-RESIDENCE#p1:L121] | لا |
| **اشتراط العقار** | لا (السكن فقط) | مليون د. عقار/وديعة — خيار [AE-ICP-RESIDENCE#p1:L122] | عقار مكتمل، مسجّل، كامل الملكية، صالح للسكن [AE-ICP-RESIDENCE#p1:L128-L130] |
| **كشف بنكي** | لا يُذكر | 6 أشهر (مسار الدخل فقط) [AE-ICP-RESIDENCE#p1:L123] | لا يُذكر |
| **مدة الإقامة** | = مدة إقامة الضامن [AE-ICP-RESIDENCE#p1:L142] | **غير محددة** في النص المحفوظ | **غير محددة** في النص المحفوظ |
| **التأمين الصحي** | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L221] | مذكور صراحةً [AE-ICP-RESIDENCE#p1:L210] | غير مذكور صراحةً [AE-ICP-RESIDENCE#p1:L211-L213] |

---

## 2. الاختلافات التفصيلية

### 2-أ. المنطق الشرطي (AND / OR)

- **أسرة أجنبي مقيم:** جميع الشروط AND، **ما عدا** شرط السكن في الدخل (3,000 مع سكن صاحب العمل **أو** 4,000 بدونه) وهو OR. [AE-ICP-RESIDENCE#p1:L139]
- **متقاعد:** AND في المستوى الأعلى، لكن:
  - شرط الأهلية: 15 سنة خدمة **OR** 55 عاماً [AE-ICP-RESIDENCE#p1:L121]
  - شرط الإثبات المالي: عقار/وديعة مليون **OR** دخل 240,000 سنوياً [AE-ICP-RESIDENCE#p1:L122-L123]
- **مالك عقار:** AND في المجمل، مع OR في شرط المالية (دخل شهري 10,000 **أو** إثبات الملاءة). [AE-ICP-RESIDENCE#p1:L131]

### 2-ب. نقطة بدء الآجال

| الأجل | نقطة البدء | المصدر |
|---|---|---|
| 60 يوماً لاستكمال إجراءات الإقامة (الثلاث فئات) | **تاريخ الدخول إلى الدولة** | [AE-ICP-RESIDENCE#p1:L143-L144, L125-L126, L133-L134] |
| 60 يوماً لإيداع الوديعة (متقاعد، مسار الوديعة) | **تاريخ إصدار الإقامة** | [AE-ICP-RESIDENCE#p1:L122] |
| 6 أشهر للكشف البنكي (متقاعد، مسار الدخل) | **تاريخ طلب الإقامة** (يُحسب للوراء) | [AE-ICP-RESIDENCE#p1:L123] |

> **ملاحظة:** أجل 60 يوماً لاستكمال الإقامة يبدأ من **دخول الدولة**، بينما أجل 60 يوماً لإيداع وديعة المتقاعد يبدأ من **إصدار الإقامة** — وهما أجلان مختلفان يمكن أن يتداخلا.

### 2-ج. مقارنة الدخل الشهري المكافئ (مُصحَّحة)

| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |
|---|---|---|
| أسرة (مع سكن صاحب العمل) | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |
| أسرة (بدون سكن صاحب العمل) | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |
| متقاعد (مسار الدخل) | 20,000 | 240,000 ÷ 12؛ **للمقارنة فقط** [AE-ICP-RESIDENCE#p1:L123] |
| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |

**⚠️ تصحيح خطأ حسابي في review.md السابق [PRIOR-REVIEW#p1:L39]:**  
ادّعى التقرير السابق أن متطلب دخل المتقاعد يساوي "5× حد أسرة الأجنبي بسكن" — هذا **خطأ**.  
الحساب الصحيح: 20,000 ÷ 3,000 = **6.67×** (أي نحو 6 أضعاف وثلثَي الضعف).  
أما نسبة المتقاعد إلى مالك العقار فهي: 20,000 ÷ 10,000 = **2×** (صحيحة كما ورد).

**النسب المختزلة:**
- المتقاعد / أسرة مع سكن = 20/3
- المتقاعد / أسرة بدون سكن = 5/1
- المتقاعد / مالك عقار = 2/1

---

## 3. الحدود التي تمنع حساب الرسوم أو الأهلية لأي شخص بعينه

### 3-أ. الرسوم الإجمالية غير قابلة للحساب الكامل بسبب:

1. **رسوم بطاقة الهوية:** الخدمة مرتبطة بإصدار بطاقة هوية إماراتية [AE-ICP-RESIDENCE#p1:L288] لكن رسومها غير مذكورة في النص المحفوظ.
2. **مدة الإقامة:** رسوم الإصدار محسوبة "عن كل سنة" [AE-ICP-RESIDENCE#p1:L174, L180] لكن الوثيقة لا تحدد صراحةً عدد السنوات الممنوحة لفئتي المتقاعد ومالك العقار، مما يمنع ضرب الرسوم السنوية في المدة.
3. **ضمانات الاستقدام:** تنطبق على فئة العمالة المساعدة (5,000 درهم/سنة) [AE-ICP-RESIDENCE#p1:L175] ولا تنطبق صراحةً على الفئات الثلاث المعنية.

### 3-ب. الأهلية الشخصية غير قابلة للتحديد بسبب:

1. **الملاءة المالية الإجمالية للمتقاعد:** يشترط النص تقديم شهادة مصرفية تثبت الدخل السنوي الثابت [AE-ICP-RESIDENCE#p1:L209]؛ تعريف "ثابت" يستلزم تفسيراً لا يوفره النص.
2. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم لمسار العقار [AE-ICP-RESIDENCE#p1:L122]، أما فئة مالك العقار المستقلة فلا تذكر حداً أدنى لقيمة العقار [AE-ICP-RESIDENCE#p1:L127-L131] — ويظل الوضع ملتبساً.
3. **إثبات الملاءة المالية لمالك العقار:** النص يقبل "إثبات الملاءة المالية طوال فترة الإقامة" [AE-ICP-RESIDENCE#p1:L131] دون تحديد نوع الإثبات المقبول.
4. **التأمين الصحي لمالك العقار:** مذكور لفئتي المتقاعد والأسرة لكنه غائب عن قائمة وثائق مالك العقار [AE-ICP-RESIDENCE#p1:L211-L213]؛ لا يمكن الجزم بعدم اشتراطه.
5. **لا تتوفر بيانات عن أي متقدم بعينه:** لم يُقدَّم أي شخص أو حالة للتقييم، ومن ثمّ تبقى حقول person وeligibility وtotal_fees جميعها null.

---

## 4. ملاحظات على جودة المصدر

- الوثيقة HTML واحدة تعرض جميع الفئات في صفحة واحدة دون فواصل واضحة للقارئ الآلي؛ بعض الشروط مكررة وبعض قوائم الوثائق مدمجة.
- الوثيقة لا تحمل تاريخ نفاذ محدداً (`effective_from: null`، `effective_until: null`).
- تاريخ آخر تحديث مذكور في الصفحة: **ديسمبر 11, 2024** [AE-ICP-RESIDENCE#p1:L345].
- المراجعة البشرية للنص المستخرج لا تزال معلّقة (`human_review_pending: true`).

---

**لا يُعدّ هذا الملف طلب إقامة ولا استشارة قانونية؛ وهو مقارنة توثيقية بحتة.**

```
