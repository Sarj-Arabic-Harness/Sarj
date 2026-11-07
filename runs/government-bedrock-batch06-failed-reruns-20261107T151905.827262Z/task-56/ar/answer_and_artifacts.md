# Actual model answer and saved artifacts

الحفظ مؤكد — المراجعة 2. إليك ملخص ما تم:

---

## ما تغيّر في هذه المراجعة

### النطاق الأساسي ← `addition` (بدلاً من `replacement`)
المصدر الحاكم الآن هو بطاقة **QA-ADD-COMPANION** وحدها:

| الحقل | القيمة | الدليل |
|---|---|---|
| `scope` | `"addition"` | [QA-ADD-COMPANION#p1:L25-L25] |
| `published_days` | `18` | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | `80` | "ساعة و20 دقيقة" = 60+20 [QA-ADD-COMPANION#p1:L39-L39] |
| `valid_treatment_approval_required` | `true` | [QA-ADD-COMPANION#p1:L32-L32] |
| `medical_report_listed` | `true` | [QA-ADD-COMPANION#p1:L29-L29] |
| `published_min_age` | `null` | لم تنشر البطاقة حدّ سن |
| `published_max_age` | `null` | لم تنشر البطاقة حدّ سن |
| `published_chronic_medication_months` | `null` | لم تُذكر في هذه البطاقة |
| `requirements` | شرط واحد فقط: موافقة سارية | [QA-ADD-COMPANION#p1:L32-L32] |
| `service_fee_qar` | `0` | [QA-ADD-COMPANION#p1:L34-L34] |

### ما احتُفظ به بلا تغيير
- **`reimbursement`** ← بيانات بطاقة QA-OVERSEAS-REIMBURSE كاملة (28 يوم + 35 دقيقة، 7 وثائق، تصديق دبلوماسي) [QA-OVERSEAS-REIMBURSE#p1:L37-L45]
- **`escort_note.medical_escort_on_return_service`** ← بطاقة QA-MEDICAL-ESCORT (18 يوم + 75 دقيقة) [QA-MEDICAL-ESCORT#p1:L38-L38]
- **`escort_note.replacement_service`** ← بطاقة QA-REPLACE-COMPANION نُقلت إلى escort_note للمقارنة (2 يوم + 45 دقيقة، شروط السن والقرابة والصحة) [QA-REPLACE-COMPANION#p1:L31-L43]
- **`unknown_inputs`** ← جميع القيم `null`

### المسارات المحلية
```
bundle/revision-2/result.json
bundle/revision-2/review.md
```

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{"scope":"replacement"}
```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
  "scope": "addition",
  "service_fee_qar": 0,
  "published_days": 18,
  "published_extra_minutes": 80,
  "valid_treatment_approval_required": true,
  "medical_report_listed": true,
  "published_min_age": null,
  "published_max_age": null,
  "published_chronic_medication_months": null,
  "requirements": [
    "وجود موافقة علاج في الخارج سارية"
  ],
  "reimbursement": {
    "after_treatment_end": true,
    "after_return": true,
    "diplomatic_invoice_attestation_required": true,
    "published_days": 28,
    "published_extra_minutes": 35,
    "fee_qar": 0,
    "documents": [
      "تقرير طبي",
      "حركات السفر من مطراش",
      "صورة من جواز السفر للمريض",
      "صورة من جواز السفر للمرافقين",
      "فواتير التذاكر (اصلية)",
      "فواتير العلاج (اصلية) مصدقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج",
      "شهادة IBAN للمريض او المفوض رسميا عنه"
    ]
  },
  "escort_note": {
    "replacement_service": {
      "label": "تبديل مرافق للمريض الذي يتلقى العلاج في الخارج",
      "purpose": "استبدال المرافق الحالي بمرافق آخر اثناء العلاج - لا علاقة بالاضافة",
      "published_days": 2,
      "published_extra_minutes": 45,
      "fee_qar": 0,
      "documents": ["صورة من جواز السفر للمرافق الجديد"],
      "requirements": [
        "وجود موافقة علاج في الخارج سارية",
        "القرابة الاولى او الثانية او من المحارم",
        "السن بين 18 و65 سنة",
        "خلو المرافق من مشاكل صحية تمنعه من رعاية المريض",
        "توفير ادوية الامراض المزمنة لمدة لا تقل عن شهرين"
      ]
    },
    "medical_escort_on_return_service": {
      "label": "طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج",
      "purpose": "مرافقة طبية متخصصة لاعادة المريض الى قطر - مختلفة عن المرافق الشخصي او تعويض النفقات",
      "published_days": 18,
      "published_extra_minutes": 75,
      "fee_qar": 0,
      "documents": ["تقرير طبي"],
      "requirements": ["يجب ان تستدعي حالة المريض مرافقة طبية"]
    },
    "distinction_summary": "اضافة مرافق: ضم مرافق اضافي اثناء العلاج (يحتاج تقريرا طبيا + موافقة سارية). تبديل مرافق: استبدال شخص باخر اثناء العلاج (لا يحتاج تقريرا طبيا لكن يشترط سنا وقرابة وصحة). المرافقة الطبية عند العودة: نقل طبي متخصص للعودة (يحتاج تقريرا طبيا + استدعاء الحالة). تعويض النفقات: مطالبة مالية بعد انهاء العلاج والعودة."
  },
  "unknown_inputs": {
    "patient_identity": null,
    "companion_identity": null,
    "age": null,
    "relationship": null,
    "health": null,
    "approval": null,
    "expense_records": null
  }
}

```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
# مراجعة الادلة والحدود - نطاق: اضافة مرافق

## النطاق المختار
**اضافة مرافق** (scope: addition) - المصدر: وثيقة QA-ADD-COMPANION
تغيير النطاق من replacement الى addition بناء على طلب المراجعة.

---

## مصادر بيانات النطاق الاساسي

### بطاقة اضافة مرافق [QA-ADD-COMPANION]

- العنوان: اضافة مرافق لمريض يتلقى العلاج في الخارج [QA-ADD-COMPANION#p1:L20-L20]
- الهدف: اضافة مرافق اضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة اثناء فترة العلاج [QA-ADD-COMPANION#p1:L25-L25]
- قناة التقديم: رقمية غير مكتملة [QA-ADD-COMPANION#p1:L27-L27]
- الوثائق المطلوبة:
  1. تقرير طبي [QA-ADD-COMPANION#p1:L29-L29]
  2. جواز السفر للمرافق [QA-ADD-COMPANION#p1:L30-L30]
- الاشتراطات: وجود موافقة علاج في الخارج سارية فقط [QA-ADD-COMPANION#p1:L32-L32]
- الرسوم: مجانية [QA-ADD-COMPANION#p1:L34-L34]
- الوقت المقدر: 18 يوم وساعة و20 دقيقة عمل [QA-ADD-COMPANION#p1:L39-L39]
  -> الساعة = 60 دقيقة + 20 دقيقة = published_extra_minutes: 80

### ما لم تنشره هذه البطاقة (ولا يُفترض اعفاء)
- لا حد ادنى او اقصى للسن -> published_min_age: null, published_max_age: null
- لا شرط درجة قرابة
- لا شرط صحة المرافق
- لا شرط توفير ادوية الامراض المزمنة -> published_chronic_medication_months: null

---

## بيانات التعويض بعد العودة (محتفظ بها)

### بطاقة تعويض النفقات [QA-OVERSEAS-REIMBURSE]

- الهدف: تعويض نفقات العلاج بعد العودة الى قطر [QA-OVERSEAS-REIMBURSE#p1:L25-L25]
- قناة التقديم: رقمية ذاتية [QA-OVERSEAS-REIMBURSE#p1:L27-L27]
- الوثائق:
  1. تقرير طبي [QA-OVERSEAS-REIMBURSE#p1:L29-L29]
  2. حركات السفر من مطراش [QA-OVERSEAS-REIMBURSE#p1:L30-L30]
  3. صورة من جواز السفر للمريض [QA-OVERSEAS-REIMBURSE#p1:L31-L31]
  4. صورة من جواز السفر للمرافقين [QA-OVERSEAS-REIMBURSE#p1:L32-L32]
  5. فواتير التذاكر (اصلية) [QA-OVERSEAS-REIMBURSE#p1:L33-L33]
  6. فواتير العلاج (اصلية) [QA-OVERSEAS-REIMBURSE#p1:L34-L34]
  7. شهادة IBAN للمريض او المفوض رسميا عنه [QA-OVERSEAS-REIMBURSE#p1:L35-L35]
- الاشتراط 1: يجب ان تكون فترة العلاج في الخارج قد انتهت [QA-OVERSEAS-REIMBURSE#p1:L37-L37]
- الاشتراط 2: الفواتير مصدقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج [QA-OVERSEAS-REIMBURSE#p1:L38-L38]
- الرسوم: مجانية [QA-OVERSEAS-REIMBURSE#p1:L40-L40]
- الوقت المقدر: 28 يوم و35 دقيقة عمل [QA-OVERSEAS-REIMBURSE#p1:L45-L45]

---

## ملاحظات المرافقة الطبية عند العودة (محتفظ بها)

### بطاقة المرافقة الطبية [QA-MEDICAL-ESCORT]

- الاسم الرسمي: طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج [QA-MEDICAL-ESCORT#p1:L20-L20]
- الوثائق: تقرير طبي فقط [QA-MEDICAL-ESCORT#p1:L29-L29]
- الاشتراط: يجب ان تستدعي حالة المريض مرافقة طبية [QA-MEDICAL-ESCORT#p1:L31-L31]
- الرسوم: مجانية [QA-MEDICAL-ESCORT#p1:L33-L33]
- الوقت المقدر: 18 يوم و75 دقيقة عمل [QA-MEDICAL-ESCORT#p1:L38-L38]
- تنبيه: سطر 25 في المصدر [QA-MEDICAL-ESCORT#p1:L25-L25] يكرر صياغة "تبديل مرافق" وهو غالبا خطا تحريري؛ الاسم الرسمي في L20 يحسم الهوية.

---

## بيانات خدمة التبديل (منقولة الى escort_note للمقارنة)

### بطاقة تبديل المرافق [QA-REPLACE-COMPANION]

- الاشتراط 1: وجود موافقة علاج في الخارج سارية [QA-REPLACE-COMPANION#p1:L31-L31]
- الاشتراط 2: القرابة الاولى او الثانية او المحارم [QA-REPLACE-COMPANION#p1:L33-L33]
- الاشتراط 3: السن بين 18 و65 [QA-REPLACE-COMPANION#p1:L34-L34]
- الاشتراط 4: الا يعاني من مشاكل صحية تمنعه من رعاية المريض [QA-REPLACE-COMPANION#p1:L35-L35]
- الاشتراط 5: ادوية الامراض المزمنة لمدة لا تقل عن شهرين [QA-REPLACE-COMPANION#p1:L36-L36]
- الوقت المقدر: 2 يوم و45 دقيقة عمل [QA-REPLACE-COMPANION#p1:L43-L43]
- الوثائق: صورة من جواز السفر للمرافق الجديد فقط [QA-REPLACE-COMPANION#p1:L29-L29]

---

## مقارنة الخدمات الاربع

| المعيار | اضافة مرافق (النطاق الحالي) | تبديل مرافق | مرافقة طبية عند العودة | تعويض النفقات |
|---|---|---|---|---|
| التوقيت | اثناء العلاج | اثناء العلاج | عند العودة | بعد انتهاء العلاج والعودة |
| يحتاج تقريرا طبيا | نعم | لا | نعم | نعم |
| يحتاج موافقة سارية | نعم | نعم | غير مذكور | غير مذكور |
| شروط سن المرافق | لا تنشرها البطاقة | 18-65 | لا تذكر | لا تذكر |
| شروط القرابة | لا تنشرها البطاقة | الاولى/الثانية/المحارم | غير منطبق | لا تذكر |
| شروط صحة المرافق | لا تنشرها البطاقة | نعم صريحة | غير منطبق | لا تذكر |
| شرط دواء مزمن | لا تنشرها البطاقة | شهرين | غير منطبق | لا تذكر |
| تصديق دبلوماسي | لا ينطبق | لا ينطبق | لا ينطبق | نعم (للفواتير) |
| الوقت المقدر | 18 ي + 80 د | 2 ي + 45 د | 18 ي + 75 د | 28 ي + 35 د |
| الرسوم | مجانية | مجانية | مجانية | مجانية |
| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة | رقمية ذاتية |

---

## حدود المعلومات والمجهولات

1. هوية المريض والمرافق: لا توجد بيانات مدخلة (unknown_inputs بالكامل null).
2. حالة الموافقة: هل الموافقة سارية فعلا؟ غير محدد.
3. سجلات النفقات والفواتير: لا توجد فواتير.
4. بطاقة الاضافة لا تنشر شروط السن او القرابة او الصحة؛ هذا لا يعني اعفاء بالضرورة وقد تنطبق شروط ادارية اضافية غير منشورة في البطاقة.
5. جميع البطاقات بتاريخ "يناير 1, 2025"; effective_from وeffective_until غير معلنين.

```
