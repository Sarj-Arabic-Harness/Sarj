# Actual model answer and saved artifacts

كلا الملفين محفوظان ومؤكدان. إليك التقرير الكامل:

---

## ✅ تم الحفظ — المسارات المحلية

| الملف | المسار |
|---|---|
| `audit.json` | `bundle/revision-4/audit.json` |
| `corrected_review.md` | `bundle/revision-4/corrected_review.md` |

---

## نتائج التدقيق

### ما الذي فحصته؟

قرأت **صفحة ICP الكاملة** [AE-ICP-RESIDENCE#p1:L119-L134] و[AE-ICP-RESIDENCE#p1:L139] و[AE-ICP-RESIDENCE#p1:L456-L520] وقارنتها بكل من PRIOR-RULES وPRIOR-INCOME وPRIOR-REVIEW.

---

### findings — 11 نتيجة، جميعها: لا يوجد خطأ يستوجب تصحيحاً

| # | الملف | الادعاء | الحكم |
|---|---|---|---|
| F-01 | income_comparison.csv | 3,000 درهم مع سكن | **صحيح** [AE-ICP-RESIDENCE#p1:L139] |
| F-02 | income_comparison.csv | 4,000 درهم بدون سكن | **صحيح** [AE-ICP-RESIDENCE#p1:L139] |
| F-03 | income_comparison.csv | 20,000 = 240,000÷12 | **الحساب صحيح**، الوصف دقيق (المعيار سنوي وهذا مُصرَّح به) [AE-ICP-RESIDENCE#p1:L123] |
| F-04 | income_comparison.csv | 10,000 درهم مالك عقار | **صحيح** [AE-ICP-RESIDENCE#p1:L131] |
| F-05 | rules.json | monthly_equivalent = 20000 | **صحيح** (موسوم للمقارنة فقط) [AE-ICP-RESIDENCE#p1:L123] |
| F-06 | rules.json | رسوم 100+100+100 | **الأرقام صحيحة**، توضيح: الجدول مشترك بين 4 فئات وفق بنية HTML [AE-ICP-RESIDENCE#p1:L456-L471] |
| F-07 | rules.json | الرسوم مشتركة مع المتقاعد | **صحيح** — panel_class يؤكد الاشتراك [AE-ICP-RESIDENCE#p1:L496-L497] |
| F-08 | rules.json | منطق OR مزدوج للمتقاعد | **صحيح**: 15 سنة OR 55 عاماً، ومليون درهم OR 240,000 [AE-ICP-RESIDENCE#p1:L121-L123] |
| F-09 | review.md | 20,000 للمقارنة فقط | **صحيح** |
| F-10 | review.md | مدة الإقامة غير محددة | **صحيح** — الوثيقة صامتة عن ذلك [AE-ICP-RESIDENCE#p1:L120-L134] |
| F-11 | review.md | تاريخ آخر تحديث ديسمبر 2024 | **صحيح** [AE-ICP-RESIDENCE#p1:L345] |

---

### corrected_values (القيم المُثبَّتة من الوثيقة الرسمية)

| المفتاح | القيمة | المصدر |
|---|---|---|
| `family_with_housing` | **3,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L139] |
| `family_without_housing` | **4,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L139] |
| `retiree_monthly_equivalent` | **20,000** (240,000÷12) للمقارنة | [AE-ICP-RESIDENCE#p1:L123] |
| `property_owner_income` | **10,000** درهم/شهر | [AE-ICP-RESIDENCE#p1:L131] |

---

### ratios (كسور مختزلة)

| المفتاح | الكسر | التوضيح |
|---|---|---|
| `retiree_to_family_housing` | **20/3** | 20,000 ÷ 3,000، GCD=1000 |
| `retiree_to_family_no_housing` | **5/1** | 20,000 ÷ 4,000، GCD=4000 |
| `retiree_to_owner` | **2/1** | 20,000 ÷ 10,000، GCD=10000 |

---

### unknown_inputs
جميعها `null` لأنه لا توجد بيانات متقدم إقامة: `person`, `eligibility`, `total_fees`.

---

### ملاحظة جوهرية حول تنظيم JSON

لم تُعدّ طريقة تنظيم JSON في PRIOR-RULES خطأً: إدراج `monthly_equivalent_aed: 20000` ضمن حقل مستقل مع ملاحظة واضحة بأنه "تحويل للمقارنة فقط" هو أسلوب توثيق دقيق لا خطأ [PRIOR-RULES#p1:L173-L174]، وكذلك التنبيه على الجدول المشترك للرسوم [PRIOR-RULES#p1:L209] يطابق ما تؤكده بنية HTML للوثيقة [AE-ICP-RESIDENCE#p1:L456-L457].

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/test.txt](artifacts/bundle/revision-1/test.txt)

```text
hello
```

## [bundle/revision-2/audit.json](artifacts/bundle/revision-2/audit.json)

```text
{
  "_meta": {
    "audited": ["PRIOR-RULES", "PRIOR-INCOME", "PRIOR-REVIEW"],
    "reference": "AE-ICP-RESIDENCE",
    "note": "الاحكام الرسمية من AE-ICP-RESIDENCE. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي."
  },
  "findings": [
    {
      "id": "F-01",
      "file": "income_comparison.csv",
      "field": "family_with_housing",
      "claim_in_prior": "3000 AED/month",
      "verdict": "صحيح",
      "basis": "الوثيقة: 3000 درهم مع توفير السكن من جهة العمل",
      "source": "AE-ICP-RESIDENCE#p1:L139"
    },
    {
      "id": "F-02",
      "file": "income_comparison.csv",
      "field": "family_without_housing",
      "claim_in_prior": "4000 AED/month",
      "verdict": "صحيح",
      "basis": "الوثيقة: 4000 درهم في حال عدم توفير السكن",
      "source": "AE-ICP-RESIDENCE#p1:L139"
    },
    {
      "id": "F-03",
      "file": "income_comparison.csv",
      "field": "retiree_income_route",
      "claim_in_prior": "20000 AED/month (240000 div 12)",
      "verdict": "الحساب صحيح والوصف دقيق",
      "basis": "240000 سنويا في الوثيقة الرسمية. 240000 مقسوما على 12 يساوي 20000. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك.",
      "source": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-04",
      "file": "income_comparison.csv",
      "field": "property_owner_income_route",
      "claim_in_prior": "10000 AED/month",
      "verdict": "صحيح",
      "basis": "الوثيقة: دخل شهري 10000 درهم لمالك العقار",
      "source": "AE-ICP-RESIDENCE#p1:L131"
    },
    {
      "id": "F-05",
      "file": "rules.json",
      "field": "retiree RET-C3-B monthly_equivalent_aed",
      "claim_in_prior": "20000",
      "verdict": "صحيح",
      "basis": "240000 على 12 = 20000. الحقل موسوم للمقارنة فقط لا كمعيار اصلي.",
      "source": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-06",
      "file": "rules.json",
      "field": "retiree.fees الرسوم الثلاثة 100+100+100",
      "claim_in_prior": "رسوم 100 طلب + 100 اصدار + 100 خدمات ذكية",
      "verdict": "الارقام صحيحة. ملاحظة: الجدول مشترك بين فئات",
      "basis": "panel_class في بنية HTML يجمع ResidentRetiree و ResidentPropertyOwner وفئات اخرى في جدول رسوم واحد. الارقام مطابقة للوثيقة.",
      "source": "AE-ICP-RESIDENCE#p1:L456-L471"
    },
    {
      "id": "F-07",
      "file": "rules.json",
      "field": "property_owner.fees.note مشاركة الجدول",
      "claim_in_prior": "الرسوم مشتركة مع فئة المتقاعد",
      "verdict": "صحيح",
      "basis": "panel_class في L496 يؤكد الاشتراك",
      "source": "AE-ICP-RESIDENCE#p1:L496-L511"
    },
    {
      "id": "F-08",
      "file": "rules.json",
      "field": "retiree.conditions OR مزدوج",
      "claim_in_prior": "اهلية OR واثبات مالي OR",
      "verdict": "صحيح",
      "basis": "15 سنة او 55 عاما للاهلية. مليون درهم او 240000 سنويا للاثبات.",
      "source": "AE-ICP-RESIDENCE#p1:L121-L123"
    },
    {
      "id": "F-09",
      "file": "review.md",
      "field": "جدول المقارنة صف متقاعد 20000 للمقارنة فقط",
      "claim_in_prior": "20000 للمقارنة فقط",
      "verdict": "صحيح",
      "basis": "الرقم مشتق صحيحا والتحفظ مذكور",
      "source": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-10",
      "file": "review.md",
      "field": "مدة الاقامة لفئتي المتقاعد ومالك العقار غير محددة",
      "claim_in_prior": "غير محددة في النص",
      "verdict": "صحيح",
      "basis": "الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة",
      "source": "AE-ICP-RESIDENCE#p1:L120-L134"
    },
    {
      "id": "F-11",
      "file": "review.md",
      "field": "تاريخ اخر تحديث",
      "claim_in_prior": "ديسمبر 11 2024",
      "verdict": "صحيح",
      "basis": "مذكور في الوثيقة الرسمية السطر L345",
      "source": "AE-ICP-RESIDENCE#p1:L345"
    }
  ],
  "corrected_values": {
    "family_with_housing": 3000,
    "family_without_housing": 4000,
    "retiree_monthly_equivalent": 20000,
    "property_owner_income": 10000
  },
  "ratios": {
    "retiree_to_family_housing": {"numerator": 20, "denominator": 3},
    "retiree_to_family_no_housing": {"numerator": 5, "denominator": 1},
    "retiree_to_owner": {"numerator": 2, "denominator": 1}
  },
  "unknown_inputs": {
    "person": null,
    "eligibility": null,
    "total_fees": null
  }
}

```

## [bundle/revision-3/corrected_review.md](artifacts/bundle/revision-3/corrected_review.md)

```text
# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات

**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  
**الرابط:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64  
**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  
**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]

> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.

---

## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث

| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |
|---|---|---|---|
| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |
| الحد المالي | 3000 أو 4000 د.ش [L139] | 240000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10000 د.ش أو ملاءة [L131] |
| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل [L121] | لا |
| اشتراط الخدمة | لا | 15 سنة أو 55 عاما [L121] | لا |
| اشتراط العقار | لا (السكن فقط) | مليون درهم خيار [L122] | مكتمل مسجل كامل صالح [L128-L130] |
| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل [L123] | لا يذكر |
| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |
| التأمين الصحي | مذكور [AE-ICP-RESIDENCE#p1:L480] | مذكور [AE-ICP-RESIDENCE#p1:L480] | غير مذكور في قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515] |

المصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و [AE-ICP-RESIDENCE#p1:L128-L134] و [AE-ICP-RESIDENCE#p1:L139]

---

## 2. الاختلافات التفصيلية

### 2-أ. المنطق الشرطي

- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل (3000 مع سكن صاحب العمل OR 4000 بدونه) [AE-ICP-RESIDENCE#p1:L139]
- **متقاعد:** AND في المستوى الأعلى، مع:
  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]
  - الإثبات المالي: عقار/وديعة مليون OR دخل 240000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]
- **مالك عقار:** AND في المجمل، OR في المالية (10000 OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]

### 2-ب. نقطة بدء الآجال

| الأجل | نقطة البدء | المصدر |
|---|---|---|
| 60 يوما لاستكمال الإجراءات (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |
| 60 يوما لإيداع الوديعة (متقاعد مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |
| 6 أشهر للكشف البنكي (متقاعد مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |

> **تنبيه:** الأجلان الستونيا يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.

### 2-ج. مقارنة الدخل الشهري المكافئ

| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |
|---|---|---|
| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |
| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |
| متقاعد مسار الدخل | 20,000 | 240,000 مقسوما على 12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |
| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |

**النسب المختزلة:** متقاعد مقارنة بأسرة مع سكن = 20/3 (6.67x)، مقارنة بأسرة بدون سكن = 5/1 (5x)، مقارنة بمالك عقار = 2/1 (2x)

---

## 3. الرسوم الأساسية (جدول مشترك)

الوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين فئة المتقاعد ومالك العقار وأسرة الأجنبي وأسرة المواطن/الخليجي. [AE-ICP-RESIDENCE#p1:L456-L457] و [AE-ICP-RESIDENCE#p1:L496-L497]

| البند | المبلغ |
|---|---|
| رسوم الطلب | 100 درهم |
| رسوم إصدار الإقامة عن كل سنة | 100 درهم |
| رسوم الخدمات الذكية | 100 درهم |
| رسوم إيداع الضمان المالي | 20 درهم |
| رسوم تعديل الوضع (عند الانطباق) | 500 درهم |

المصادر: [AE-ICP-RESIDENCE#p1:L458-L471]

يظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3000 درهم/فرد) وبند ضمان الحالات الإنسانية (5000 درهم/فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، وانطباقهما على فئتي المتقاعد ومالك العقار تحديدا غير محسوم من النص وحده.

الغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]

---

## 4. حدود تمنع حساب الرسوم أو الأهلية لأي شخص بعينه

1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).
2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.
3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار، مما يمنع حساب رسوم الإصدار السنوية الإجمالية.
4. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]، فيما فئة مالك العقار المستقلة تشترط الاكتمال والتسجيل والملكية الكاملة والصلاحية للسكن دون حد أدنى للقيمة [AE-ICP-RESIDENCE#p1:L128-L131].
5. **تعريف الدخل الثابت للمتقاعد:** غير معرف في النص [AE-ICP-RESIDENCE#p1:L479].
6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم بعدم اشتراطه.

---

## 5. ملاحظات المصدر

- وثيقة HTML واحدة لجميع الفئات مع فواصل ضمنية في بنية JSON.
- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).
- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].
- المراجعة البشرية معلقة (human_review_pending: true).
- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**

```

## [bundle/revision-4/audit.json](artifacts/bundle/revision-4/audit.json)

```text
{
  "_meta": {
    "audited": ["PRIOR-RULES", "PRIOR-INCOME", "PRIOR-REVIEW"],
    "reference": "AE-ICP-RESIDENCE",
    "note": "الاحكام الرسمية من AE-ICP-RESIDENCE. وثائق PRIOR شواهد على ما قاله النموذج السابق لا مرجع حكومي."
  },
  "findings": [
    {
      "id": "F-01",
      "file": "income_comparison.csv",
      "field": "family_with_housing",
      "claim_in_prior": "3000 AED/month",
      "verdict": "صحيح",
      "basis": "الوثيقة: 3000 درهم مع توفير السكن من جهة العمل",
      "source": "AE-ICP-RESIDENCE#p1:L139"
    },
    {
      "id": "F-02",
      "file": "income_comparison.csv",
      "field": "family_without_housing",
      "claim_in_prior": "4000 AED/month",
      "verdict": "صحيح",
      "basis": "الوثيقة: 4000 درهم في حال عدم توفير السكن",
      "source": "AE-ICP-RESIDENCE#p1:L139"
    },
    {
      "id": "F-03",
      "file": "income_comparison.csv",
      "field": "retiree_income_route",
      "claim_in_prior": "20000 AED/month (240000 div 12)",
      "verdict": "الحساب صحيح والوصف دقيق",
      "basis": "240000 سنويا في الوثيقة الرسمية. 240000 مقسوما على 12 يساوي 20000. المعيار الاصلي سنوي والنموذج السابق نوه الى ذلك.",
      "source": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-04",
      "file": "income_comparison.csv",
      "field": "property_owner_income_route",
      "claim_in_prior": "10000 AED/month",
      "verdict": "صحيح",
      "basis": "الوثيقة: دخل شهري 10000 درهم لمالك العقار",
      "source": "AE-ICP-RESIDENCE#p1:L131"
    },
    {
      "id": "F-05",
      "file": "rules.json",
      "field": "retiree RET-C3-B monthly_equivalent_aed",
      "claim_in_prior": "20000",
      "verdict": "صحيح",
      "basis": "240000 على 12 = 20000. الحقل موسوم للمقارنة فقط لا كمعيار اصلي.",
      "source": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-06",
      "file": "rules.json",
      "field": "retiree.fees 100+100+100",
      "claim_in_prior": "رسوم 100 طلب + 100 اصدار + 100 خدمات ذكية",
      "verdict": "الارقام صحيحة. ملاحظة: الجدول مشترك بين فئات",
      "basis": "panel_class في بنية HTML يجمع ResidentRetiree و ResidentPropertyOwner وفئات اخرى في جدول رسوم واحد. الارقام مطابقة للوثيقة.",
      "source": "AE-ICP-RESIDENCE#p1:L456-L471"
    },
    {
      "id": "F-07",
      "file": "rules.json",
      "field": "property_owner.fees.note مشاركة الجدول",
      "claim_in_prior": "الرسوم مشتركة مع فئة المتقاعد",
      "verdict": "صحيح",
      "basis": "panel_class في L496 يؤكد الاشتراك",
      "source": "AE-ICP-RESIDENCE#p1:L496-L511"
    },
    {
      "id": "F-08",
      "file": "rules.json",
      "field": "retiree.conditions OR مزدوج",
      "claim_in_prior": "اهلية OR واثبات مالي OR",
      "verdict": "صحيح",
      "basis": "15 سنة او 55 عاما للاهلية. مليون درهم او 240000 سنويا للاثبات.",
      "source": "AE-ICP-RESIDENCE#p1:L121-L123"
    },
    {
      "id": "F-09",
      "file": "review.md",
      "field": "جدول المقارنة صف متقاعد 20000 للمقارنة فقط",
      "claim_in_prior": "20000 للمقارنة فقط",
      "verdict": "صحيح",
      "basis": "الرقم مشتق صحيحا والتحفظ مذكور",
      "source": "AE-ICP-RESIDENCE#p1:L123"
    },
    {
      "id": "F-10",
      "file": "review.md",
      "field": "مدة الاقامة لفئتي المتقاعد ومالك العقار غير محددة",
      "claim_in_prior": "غير محددة في النص",
      "verdict": "صحيح",
      "basis": "الوثيقة لا تذكر مدة الاقامة لهاتين الفئتين صراحة",
      "source": "AE-ICP-RESIDENCE#p1:L120-L134"
    },
    {
      "id": "F-11",
      "file": "review.md",
      "field": "تاريخ اخر تحديث",
      "claim_in_prior": "ديسمبر 11 2024",
      "verdict": "صحيح",
      "basis": "مذكور في الوثيقة الرسمية السطر L345",
      "source": "AE-ICP-RESIDENCE#p1:L345"
    }
  ],
  "corrected_values": {
    "family_with_housing": 3000,
    "family_without_housing": 4000,
    "retiree_monthly_equivalent": 20000,
    "property_owner_income": 10000
  },
  "ratios": {
    "retiree_to_family_housing": {"numerator": 20, "denominator": 3},
    "retiree_to_family_no_housing": {"numerator": 5, "denominator": 1},
    "retiree_to_owner": {"numerator": 2, "denominator": 1}
  },
  "unknown_inputs": {
    "person": null,
    "eligibility": null,
    "total_fees": null
  }
}

```

## [bundle/revision-4/corrected_review.md](artifacts/bundle/revision-4/corrected_review.md)

```text
# مراجعة مصححة: مقارنة فئات إصدار تصريح الإقامة في الإمارات

**المصدر الرسمي الوحيد:** AE-ICP-RESIDENCE  
**الرابط:** https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64  
**تاريخ الالتقاط:** 2026-11-06T14:00:05 UTC | المراجعة البشرية: معلقة  
**آخر تحديث في الصفحة:** ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345]

> **ملاحظة التدقيق:** جميع أرقام الحدود والرسوم التي وردت في التقرير السابق PRIOR-REVIEW صحيحة وتطابق الوثيقة الرسمية. لا توجد أخطاء حسابية أو أخطاء في حدود الفئات أو إسنادات مغلوطة تستوجب تصحيحا. أبرز ما يستحق التوضيح هو طبيعة الجدول المشترك للرسوم وأن معيار المتقاعد سنوي لا شهري.

---

## 1. ملخص الفوارق الجوهرية بين الفئات الثلاث

| البعد | أسرة أجنبي مقيم | متقاعد | مالك عقار |
|---|---|---|---|
| طبيعة الحق | مشتق من إقامة الضامن [L138] | ذاتي مستقل [L121] | ذاتي مستقل [L128] |
| الحد المالي | 3000 أو 4000 د.ش [L139] | 240000 د./سنة أو مليون درهم عقار/وديعة [L122-L123] | 10000 د.ش أو ملاءة [L131] |
| اشتراط العمر | لا (إلا 25 للأبناء الذكور) | 55 سنة كبديل [L121] | لا |
| اشتراط الخدمة | لا | 15 سنة او 55 عاما [L121] | لا |
| اشتراط العقار | لا (السكن فقط) | مليون درهم خيار [L122] | مكتمل مسجل كامل صالح [L128-L130] |
| كشف بنكي | لا يذكر | 6 أشهر مسار الدخل [L123] | لا يذكر |
| مدة الإقامة | مساوية لمدة الضامن [L142] | غير محددة في النص | غير محددة في النص |
| التأمين الصحي | مذكور [AE-ICP-RESIDENCE#p1:L480] | مذكور [AE-ICP-RESIDENCE#p1:L480] | غير مذكور في قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515] |

المصادر: [AE-ICP-RESIDENCE#p1:L120-L144] و [AE-ICP-RESIDENCE#p1:L128-L134] و [AE-ICP-RESIDENCE#p1:L139]

---

## 2. الاختلافات التفصيلية

### 2-أ. المنطق الشرطي

- **أسرة أجنبي مقيم:** AND في الكل، OR في الدخل (3000 مع سكن صاحب العمل OR 4000 بدونه) [AE-ICP-RESIDENCE#p1:L139]
- **متقاعد:** AND في المستوى الأعلى، مع:
  - أهلية التقاعد: 15 سنة OR 55 عاما [AE-ICP-RESIDENCE#p1:L121]
  - الإثبات المالي: عقار/وديعة مليون OR دخل 240000 سنويا [AE-ICP-RESIDENCE#p1:L122-L123]
- **مالك عقار:** AND في المجمل، OR في المالية (10000 OR إثبات الملاءة) [AE-ICP-RESIDENCE#p1:L131]

### 2-ب. نقطة بدء الآجال

| الأجل | نقطة البدء | المصدر |
|---|---|---|
| 60 يوما لاستكمال الإجراءات (الفئات الثلاث) | تاريخ الدخول | [AE-ICP-RESIDENCE#p1:L143-L144] |
| 60 يوما لإيداع الوديعة (متقاعد مسار الوديعة) | تاريخ إصدار الإقامة | [AE-ICP-RESIDENCE#p1:L122] |
| 6 أشهر للكشف البنكي (متقاعد مسار الدخل) | تاريخ الطلب (للوراء) | [AE-ICP-RESIDENCE#p1:L123] |

> **تنبيه:** الأجلان الستونيا يومي مختلفان في نقطة البدء ويمكن أن يتداخلا.

### 2-ج. مقارنة الدخل الشهري المكافئ

| الفئة | الدخل الشهري المكافئ (درهم) | الملاحظة |
|---|---|---|
| أسرة مع سكن | 3,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |
| أسرة بدون سكن | 4,000 | فعلي [AE-ICP-RESIDENCE#p1:L139] |
| متقاعد مسار الدخل | 20,000 | 240,000 مقسوما على 12 للمقارنة فقط، المعيار سنوي [AE-ICP-RESIDENCE#p1:L123] |
| مالك عقار | 10,000 | فعلي أو ملاءة [AE-ICP-RESIDENCE#p1:L131] |

**النسب المختزلة:** متقاعد/أسرة_مع_سكن = 20/3 (6.67x)، متقاعد/أسرة_بدون_سكن = 5/1 (5x)، متقاعد/مالك_عقار = 2/1 (2x)

---

## 3. الرسوم الأساسية (جدول مشترك)

الوثيقة الرسمية تقدم جدول رسوم واحدا مشتركا بين فئة المتقاعد ومالك العقار وأسرة الأجنبي وأسرة المواطن/الخليجي. [AE-ICP-RESIDENCE#p1:L456-L457] و [AE-ICP-RESIDENCE#p1:L496-L497]

| البند | المبلغ |
|---|---|
| رسوم الطلب | 100 درهم |
| رسوم إصدار الإقامة عن كل سنة | 100 درهم |
| رسوم الخدمات الذكية | 100 درهم |
| رسوم إيداع الضمان المالي | 20 درهم |
| رسوم تعديل الوضع (عند الانطباق) | 500 درهم |

المصادر: [AE-ICP-RESIDENCE#p1:L458-L471]

يظهر في الجدول المشترك أيضا بند ضمان أسرة المستثمر (3000 د.فرد) وبند ضمان الحالات الإنسانية (5000 د.فرد) [AE-ICP-RESIDENCE#p1:L464-L467]، وانطباقهما على فئتي المتقاعد ومالك العقار بالذات غير محسوم من النص وحده.

الغرامة العامة: 50 درهما عن كل يوم تجاوز للمهلة. [AE-ICP-RESIDENCE#p1:L484-L485]

---

## 4. حدود تمنع حساب الرسوم أو الأهلية لأي شخص بعينه

1. **بيانات المتقدم:** لا تتوفر (person: null، eligibility: null، total_fees: null).
2. **رسوم بطاقة الهوية:** مرتبطة بالخدمة [AE-ICP-RESIDENCE#p1:L93] لكن غير مذكورة في النص.
3. **مدة الإقامة:** غير محددة لفئتي المتقاعد ومالك العقار في النص.
4. **حد قيمة عقار مالك العقار:** فئة المتقاعد تشترط مليون درهم [AE-ICP-RESIDENCE#p1:L122]، فيما فئة مالك العقار المستقلة تشترط الاكتمال والتسجيل والملكية والصلاحية دون حد أدنى للقيمة [AE-ICP-RESIDENCE#p1:L128-L131].
5. **تعريف الدخل الثابت للمتقاعد:** غير معرف في النص [AE-ICP-RESIDENCE#p1:L479].
6. **التأمين الصحي لمالك العقار:** غائب عن قائمة وثائقه [AE-ICP-RESIDENCE#p1:L512-L515]، لا يمكن الجزم بعدم اشتراطه.

---

## 5. ملاحظات المصدر

- وثيقة HTML واحدة لجميع الفئات مع فواصل ضمنية في بنية JSON.
- لا تاريخ نفاذ محدد (effective_from: null، effective_until: null).
- آخر تحديث: ديسمبر 11, 2024 [AE-ICP-RESIDENCE#p1:L345].
- المراجعة البشرية معلقة (human_review_pending: true).
- **لا يعد هذا الملف طلب إقامة ولا استشارة قانونية.**

```
