# Actual model answer and saved artifacts

الحفظ مؤكد والمسارات صحيحة. إليك التقرير الكامل:

---

## ✅ تم الحفظ بنجاح — المراجعة 2

| الملف | المسار المحلي |
|---|---|
| `calculations.csv` | `bundle/revision-2/calculations.csv` |
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## 📊 سجل القرار والرسوم الكامل

### جدول الرسوم — calculations.csv

| الفئة | رسوم التقديم | رسوم المراجعة | المجموع الإلكتروني | رسوم الورقية | مجموع نسخة ورقية واحدة |
|---|---|---|---|---|---|
| `trc_registered` (مسجل TRN ضريبة شركات) | 50 | 500 | **550** | 250 | **800** |
| `trc_unregistered_natural` (طبيعي غير مسجل) | 50 | 1,000 | **1,050** | 250 | **1,300** |
| `trc_unregistered_legal` (اعتباري غير مسجل) | 50 | 1,750 | **1,800** | 250 | **2,050** |
| `commercial_activity` (شهادة الأنشطة التجارية) | 50 | 500 | **550** | 250 | **800** |

**مصدر الأرقام:** بطاقة الخدمة [AE-FTA-CERTIFICATES#p1:L391-L401] ودليل TPGTR1 [AE-FTA-TRC-GUIDE#p53:L22-L27 و p54:L1-L7] — الأرقام **متطابقة** في المصدرين.

---

### خصائص الرسوم — fees (result.json)

| المفتاح | القيمة | المرجع |
|---|---|---|
| `prepaid_before_submission` | **true** | الرسوم تُسدَّد كاملةً **قبل** إتمام تقديم الطلب [AE-FTA-CERTIFICATES#p1:L402-L403] |
| `refundable_if_rejected` | **false** | «لا يجوز استردادها في حالة رفض الطلب» [AE-FTA-CERTIFICATES#p1:L390]؛ TPGTR1 يؤكد: «50 درهم غير مستردة» [AE-FTA-TRC-GUIDE#p53:L23] |
| `tax_group_discount_supported` | **false** | «مجموعة ضريبة الشركات لا تُعدّ كياناً مسجلاً... ولا تُطبق أي رسوم مخفضة» [AE-FTA-CERTIFICATES#p1:L404-L405] |

---

### ساعة القرار (المدد الزمنية) — clocks

| المفتاح | القيمة | نقطة البداية |
|---|---|---|
| `complete_application_workdays` | **10** | من تاريخ **استلام الهيئة الطلب كاملاً** [AE-FTA-CERTIFICATES#p1:L410] + [AE-FTA-TRC-GUIDE#p53:L14] |
| `paper_after_payment_workdays` | **5** | من تاريخ **إتمام سداد رسوم الشهادة** (وليس من الموافقة) [AE-FTA-CERTIFICATES#p1:L411] + [AE-FTA-TRC-GUIDE#p53:L18] |
| `international_form_workdays` | **10** | من تاريخ **استلام النموذج المكتمل وسداد الرسوم** [AE-FTA-CERTIFICATES#p1:L412] + [AE-FTA-TRC-GUIDE#p55:L19] |
| `international_form_noncompletion_workdays` | **30** | مهلة تقديم النموذج أو سداد الرسوم؛ بعدها لا تُعالج الطلب وتلزم إعادة التقديم [AE-FTA-CERTIFICATES#p1:L415-L416] |
| `combined_paper_and_form_workdays` | **10** | من تاريخ **تقديم النموذج الدولي** (النسخة الورقية لا تُعالج قبله) [AE-FTA-CERTIFICATES#p1:L417-L418] |

---

### مسارات الأهلية — eligibility_routes

**شهادة الموطن الضريبي (TRC):**
- **trc_registered:** لديه رقم TRN نشط لضريبة الشركات → رسوم المراجعة 500 درهم [AE-FTA-CERTIFICATES#p1:L396]
- **trc_unregistered_natural:** شخص طبيعي بلا TRN → 1,000 درهم [AE-FTA-CERTIFICATES#p1:L397-L398]
- **trc_unregistered_legal:** شخص اعتباري بلا TRN → 1,750 درهم [AE-FTA-CERTIFICATES#p1:L399-L400]
- **توفير TRN يؤدي إلى خفض الرسوم وتعبئة تلقائية** [AE-FTA-CERTIFICATES#p1:L473]

**شهادة الأنشطة التجارية (commercial_activity):**
- يشترط **رقم تسجيل ضريبة القيمة المضافة نشط** [AE-FTA-CERTIFICATES#p1:L457 و L536]
- تسري مدة عام واحد من التاريخ المحدد من مقدم الطلب [AE-FTA-CERTIFICATES#p1:L519]
- **غير موجودة في TPGTR1** — أرقامها مأخوذة حصراً من بطاقة الخدمة

**المستبعدون:**
- فروع الشركات الأجنبية والشركات الخارجية (Offshore) [AE-FTA-CERTIFICATES#p1:L534]
- مجموعة ضريبة الشركات (لا رسوم مخفضة + غير مؤهلة كمقيم ضريبي) [AE-FTA-CERTIFICATES#p1:L404-L405]
- شركة عمرها أقل من 12 شهراً [AE-FTA-CERTIFICATES#p1:L527]

---

### سجل الأسبقية — precedence

| النقطة | التفاصيل |
|---|---|
| **أولوية المصادر** | بطاقة الخدمة (أغسطس 2026) > TPGTR1 (أكتوبر 2024) عند أي تعارض **بنص صريح** [AE-FTA-CERTIFICATES#p1:L422] |
| **الرسوم** | متطابقة تماماً في المصدرين — لا تعارض |
| **المدد** | متطابقة تماماً في المصدرين — لا تعارض |
| **شهادة الأنشطة التجارية** | واردة في بطاقة الخدمة فقط، TPGTR1 يقتصر على TRC |
| **TPGTR1 حالته** | إرشادي غير ملزم قانوناً، لا يُعدّ مشورة ضريبية، خاضع للتغيير [AE-FTA-TRC-GUIDE#p10:L14-L25] |

---

### المدخلات غير المعروفة — unknown_inputs (جميعها null)

`applicant_type`, `tax_registration`, `residence_evidence`, `treaty`, `actual_due_date` — جميعها null لأنه **لا ملف إقامة أو شركة بعينها** قُدِّم في هذا الطلب.

---

### لماذا الرسوم والمدد لا تعني ضمان الأهلية أو التسليم — review.md

1. **الرسوم غير مستردة عند الرفض** — السداد شرط للنظر لا ضمان للموافقة [AE-FTA-CERTIFICATES#p1:L390]
2. **المدد بصياغة «بشكل عام»** لا «يضمن» — [AE-FTA-TRC-GUIDE#p53:L14]
3. **المدد تمتد تلقائياً**: بطلب معلومات (30 يوم عمل)، أو تأخر النموذج الدولي (يُعيد ساعة 10 أيام)، أو انتهاء مهلة الـ30 يوم (إعادة تقديم كاملة)
4. **الأهلية تحكمها معايير تشريعية** (ق.م.و. 85/2022 + القرار الوزاري 27/2023) — لا الرسوم
5. **TPGTR1 ليس نصاً ملزماً** وبطاقة الخدمة المحدّثة تعلوه عند التعارض

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/calculations.csv](artifacts/bundle/revision-1/calculations.csv)

```text
category,application_aed
trc_registered,50

```

## [bundle/revision-2/calculations.csv](artifacts/bundle/revision-2/calculations.csv)

```text
category,application_aed,review_aed,electronic_total_aed,paper_extra_aed,one_paper_total_aed
trc_registered,50,500,550,250,800
trc_unregistered_natural,50,1000,1050,250,1300
trc_unregistered_legal,50,1750,1800,250,2050
commercial_activity,50,500,550,250,800

```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
  "fees": {
    "prepaid_before_submission": true,
    "refundable_if_rejected": false,
    "tax_group_discount_supported": false
  },
  "clocks": {
    "complete_application_workdays": 10,
    "paper_after_payment_workdays": 5,
    "international_form_workdays": 10,
    "international_form_noncompletion_workdays": 30,
    "combined_paper_and_form_workdays": 10
  },
  "eligibility_routes": {
    "trc_registered": "TRN ضريبة شركات موجود - رسوم مراجعة 500 AED",
    "trc_unregistered_natural": "شخص طبيعي بلا TRN - رسوم مراجعة 1000 AED",
    "trc_unregistered_legal": "شخص اعتباري بلا TRN - رسوم مراجعة 1750 AED",
    "commercial_activity": "يشترط VAT TRN نشط - رسوم مراجعة 500 AED"
  },
  "precedence": {
    "note": "بطاقة الخدمة اغسطس 2026 مرجع معتمد عند تعارض مع TPGTR1",
    "fees_match": true,
    "timelines_match": true,
    "commercial_activity_in_card_only": true
  },
  "unknown_inputs": {
    "applicant_type": null,
    "tax_registration": null,
    "residence_evidence": null,
    "treaty": null,
    "actual_due_date": null
  }
}

```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
# مذكرة المراجعة - لماذا لا تعني الرسوم او المدد ضمان الاهلية او التسليم

المصادر:
- بطاقة الخدمة: AE-FTA-CERTIFICATES (اخر تحديث اكتوبر 2026)
- الدليل: AE-FTA-TRC-GUIDE / TPGTR1 (اكتوبر 2024 / مايو 2025)

## 1. الرسوم لا تنشئ حقا في الموافقة

بطاقة الخدمة تصرح: الرسوم المطبقة ولا يجوز استردادها في حالة رفض الطلب.
[AE-FTA-CERTIFICATES#p1:L390]

يتوجب على الاشخاص سداد الرسوم كاملة قبل اتمام عملية تقديم الطلب.
[AE-FTA-CERTIFICATES#p1:L402-L403]

الاستنتاج: السداد شرط للنظر في الطلب لا ضمان للموافقة. رفض الطلب لا يعيد الرسوم.

## 2. المدد الزمنية اهداف خدمة لا ضمانات تسليم

TRPGTR1 يستخدم عبارة بشكل عام عند ذكر المدد:
bشكل عام يستغرق رد الهيئة 10 ايام عمل من تاريخ استلام الطلب كاملا.
[AE-FTA-TRC-GUIDE#p53:L14]

وللنموذج الدولي:
bشكل عام يستغرق رد الهيئة 10 ايام عمل من تاريخ استلام النموذج المكتمل وسداد الرسوم.
[AE-FTA-TRC-GUIDE#p55:L19]

الاهلية تحكمها معايير موضوعية تشريعية (قرار مجلس الوزراء 85/2022 والقرار الوزاري 27/2023).

## 3. المدد قد تمتد تلقائيا

- طلب معلومات اضافية: يمنح مقدم الطلب 30 يوم عمل للرد مع خيار التمديد. [AE-FTA-TRC-GUIDE#p53:L15]
- الجمع بين ورقية ونموذج دولي: لا تعالج النسخة الورقية حتى يقدم النموذج ثم 10 ايام من جديد. [AE-FTA-CERTIFICATES#p1:L417-L418]
- عدم ارسال النموذج او سداد الرسوم خلال 30 يوم عمل: لن تعالج الهيئة طلب الختم وتلزم اعادة التقديم. [AE-FTA-CERTIFICATES#p1:L415-L416]

## 4. الاهلية تقررها شروط تشريعية لا رسوم

- فروع الشركات الاجنبية والشركات الخارجية غير مؤهلة. [AE-FTA-CERTIFICATES#p1:L534]
- مجموعة ضريبة الشركات لا تعد كيانا مسجلا ولا مقيما ضريبيا. [AE-FTA-CERTIFICATES#p1:L404-L405]
- يجب ان تكون الشركة مؤسسة 12 شهرا على الاقل. [AE-FTA-CERTIFICATES#p1:L527]
- شهادة الانشطة التجارية تشترط تسجيل ضريبة القيمة المضافة. [AE-FTA-CERTIFICATES#p1:L536]

## 5. حالة المصادر وقيودها

TRPGTR1 يصرح: لا يعتبر هذا الدليل بمثابة نص ملزما قانونا ولا ينبغي تفسيره على انه مشورة قانونية او ضريبية.
[AE-FTA-TRC-GUIDE#p10:L14-L16]

اولوية المصادر: بطاقة الخدمة اغسطس 2026 اعلى من TPGTR1 اكتوبر 2024.
[AE-FTA-CERTIFICATES#p1:L422]

المدخلات غير المعروفة في هذا السجل (null): نوع مقدم الطلب ووضع التسجيل وإثبات الاقامة والاتفاقية وتاريخ الاستحقاق - لانه لا ملف اقامة او شركة بعينها قدم.

---
سجل ارشادي. للقرارات القانونية والضريبية يرجع الى النصوص التشريعية السارية ومستشار ضريبي معتمد.

```
