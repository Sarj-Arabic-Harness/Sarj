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
