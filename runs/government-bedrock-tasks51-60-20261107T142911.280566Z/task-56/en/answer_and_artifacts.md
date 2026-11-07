# Actual model answer and saved artifacts

تمّ الحفظ بنجاح في الإصدار 2. إليك ملخص ما جرى وما يحتويه كل ملف:

---

## ✅ الملفات المحفوظة — المسارات المحلية

| الملف | المسار |
|---|---|
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر في هذه المراجعة (scope: replacement → addition)

### التعديلات على `result.json`

| الحقل | القيمة السابقة (تبديل) | القيمة الجديدة (إضافة) | الدليل |
|---|---|---|---|
| `scope` | `"replacement"` | `"addition"` | — |
| `published_days` | 2 | **18** | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | 45 | **80** | [QA-ADD-COMPANION#p1:L39-L39] — ساعة (60د) + 20د = 80د؛ الأيام لم تُحوَّل |
| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] |
| `published_min_age` | 18 | **null** | بطاقة الإضافة لا تذكره [QA-ADD-COMPANION#p1:L31-L32] |
| `published_max_age` | 65 | **null** | بطاقة الإضافة لا تذكره |
| `published_chronic_medication_months` | 2 | **null** | بطاقة الإضافة لا تذكره |
| `requirements` | 5 شروط | **شرط واحد**: موافقة علاج سارية | [QA-ADD-COMPANION#p1:L32-L32] |
| وثائق الخدمة (في escort_note) | جواز المرافق الجديد | **تقرير طبي + جواز المرافق** | [QA-ADD-COMPANION#p1:L29-L30] |

### ما بقي كما هو
- **`reimbursement`**: كامل (28 يوم و35 دقيقة، 7 وثائق، اشتراطا انتهاء العلاج والتصديق الدبلوماسي) [QA-OVERSEAS-REIMBURSE#p1:L37-L45]
- **`comparison_medical_escort_on_return`**: محفوظ داخل `escort_note` (18 يوم، 75 دقيقة) [QA-MEDICAL-ESCORT#p1:L38-L38]
- **`comparison_replacement`**: نُقل إلى داخل `escort_note` للمقارنة مع الحفاظ على بياناته كاملة
- **`unknown_inputs`**: جميع القيم null كما طُلب

### تنبيه من review.md
> القيم `published_min_age / published_max_age / published_chronic_medication_months = null` تعكس فقط غياب هذه الشروط في **بطاقة الإضافة**؛ هذا لا يُثبت إعفاءً تلقائياً، إذ قد تنطبق لوائح أخرى غير مدرجة في هذه البطاقة.

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{"scope": "replacement"}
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
      "فواتير التذاكر الاصلية",
      "فواتير العلاج الاصلية",
      "شهادة IBAN للمريض او المفوض رسميا عنه"
    ]
  },
  "escort_note": {
    "addition_documents": [
      "تقرير طبي",
      "جواز السفر للمرافق"
    ],
    "comparison_replacement": {
      "scope": "replacement",
      "purpose": "استبدال المرافق القائم بمرافق اخر عند الحاجة اثناء العلاج في الخارج",
      "fee_qar": 0,
      "published_days": 2,
      "published_extra_minutes": 45,
      "documents": [
        "صورة من جواز السفر للمرافق الجديد"
      ],
      "requirements": [
        "وجود موافقة علاج في الخارج سارية",
        "ان يكون المرافق الجديد من درجة القرابة الاولى او الثانية او من المحارم",
        "الا يقل سن المرافق عن 18 ولا يزيد عن 65 عاما",
        "الا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض",
        "في حال وجود امراض مزمنة فعليه توفير ادويته لمدة لا تقل عن شهرين"
      ],
      "published_min_age": 18,
      "published_max_age": 65,
      "published_chronic_medication_months": 2
    },
    "comparison_medical_escort_on_return": {
      "purpose": "مرافقة طبية للمريض عند العودة الى قطر",
      "fee_qar": 0,
      "published_days": 18,
      "published_extra_minutes": 75,
      "documents": [
        "تقرير طبي"
      ],
      "requirements": [
        "يجب ان تستدعي حالة المريض مرافقة طبية"
      ]
    }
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
# مراجعة الادلة والحدود - حزمة اضافة مرافق وتعويض النفقات (المراجعة 2)

---

## 1. تغيير النطاق

الطلب الاصلي كان تبديل مرافق (replacement). تم تعديل النطاق في هذه المراجعة الى اضافة مرافق (addition) بناء على توجيه المستخدم. لا تغيير في بيانات اشخاص.

---

## 2. مصادر الوثائق

| معرف الوثيقة | العنوان | تاريخ الاستخراج (UTC) | مراجعة بشرية |
|---|---|---|---|
| QA-ADD-COMPANION | اضافة مرافق لمريض يتلقى العلاج في الخارج | 2026-11-07 | معلقة |
| QA-OVERSEAS-REIMBURSE | طلب تعويض نفقات علاج في الخارج | 2026-11-07 | معلقة |
| QA-REPLACE-COMPANION | تبديل مرافق (محتفظ به للمقارنة) | 2026-11-07 | معلقة |
| QA-MEDICAL-ESCORT | طلب مرافقة طبية عند العودة (محتفظ به للمقارنة) | 2026-11-07 | معلقة |

جميع الوثائق مصدرها بوابة شارك الحكومية القطرية. تاريخ الاستخراج ليس تاريخ سريان رسمي.

---

## 3. حزمة تعليمات اضافة مرافق (النطاق الاساسي)

### الهدف
اضافة مرافق اضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة اثناء فترة العلاج.
[QA-ADD-COMPANION#p1:L25-L25]

### قناة التقديم
رقمية غير مكتملة.
[QA-ADD-COMPANION#p1:L27-L27]

### الوثائق المطلوبة
1. تقرير طبي. [QA-ADD-COMPANION#p1:L29-L29]
2. جواز السفر للمرافق. [QA-ADD-COMPANION#p1:L30-L30]

### الاشتراطات
- وجود موافقة علاج في الخارج سارية. [QA-ADD-COMPANION#p1:L32-L32]

### الرسوم والوقت المقدر
- الرسوم: مجانية. [QA-ADD-COMPANION#p1:L34-L34]
- الوقت المنشور: 18 يوم وساعة و20 دقيقة عمل. [QA-ADD-COMPANION#p1:L39-L39]
  published_days = 18
  published_extra_minutes = 80 (ساعة = 60 دقيقة + 20 دقيقة؛ الايام لم تحوّل الى ساعات)

### ما لا تذكره بطاقة الاضافة
- لا تشترط سن المرافق (18-65) ولا درجة القرابة ولا الحالة الصحية ولا توفير دواء الامراض المزمنة.
- غياب هذه الشروط في البطاقة لا يعني اعفاء تلقائيا؛ قد تنطبق لوائح اخرى غير مدرجة في هذه البطاقة.

### جهة التواصل
- هاتف: 97433559950+ [QA-ADD-COMPANION#p1:L36-L36]
- بريد: mrta@moph.gov.qa [QA-ADD-COMPANION#p1:L37-L37]

---

## 4. قائمة تحضير طلب تعويض النفقات (محتفظ به كما هو)

### الهدف
تعويض المريض عن نفقات العلاج التي دفعها بعد عودته الى قطر.
[QA-OVERSEAS-REIMBURSE#p1:L25-L25]

### قناة التقديم
رقمية ذاتية (مكتملة).
[QA-OVERSEAS-REIMBURSE#p1:L27-L27]

### الوثائق المطلوبة (7 بنود)
1. تقرير طبي. [QA-OVERSEAS-REIMBURSE#p1:L29-L29]
2. حركات السفر من مطراش. [QA-OVERSEAS-REIMBURSE#p1:L30-L30]
3. صورة من جواز السفر للمريض. [QA-OVERSEAS-REIMBURSE#p1:L31-L31]
4. صورة من جواز السفر للمرافقين. [QA-OVERSEAS-REIMBURSE#p1:L32-L32]
5. فواتير التذاكر الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L33-L33]
6. فواتير العلاج الاصلية. [QA-OVERSEAS-REIMBURSE#p1:L34-L34]
7. شهادة IBAN للمريض او المفوض رسميا عنه. [QA-OVERSEAS-REIMBURSE#p1:L35-L35]

### الاشتراطات
1. يجب ان تكون فترة العلاج قد انتهت (after_treatment_end = true). [QA-OVERSEAS-REIMBURSE#p1:L37-L37]
2. يجب ان تكون الفواتير مصدقة من الممثل الدبلوماسي لدولة قطر في بلد العلاج (diplomatic_invoice_attestation_required = true). [QA-OVERSEAS-REIMBURSE#p1:L38-L38]

### الرسوم والوقت المقدر
- الرسوم: مجانية. [QA-OVERSEAS-REIMBURSE#p1:L40-L40]
- الوقت المنشور: 28 يوم و35 دقيقة عمل. [QA-OVERSEAS-REIMBURSE#p1:L45-L45]
  published_days = 28, published_extra_minutes = 35.

---

## 5. المقارنة بين الخدمات الثلاث ذات الصلة

| الخاصية | اضافة مرافق (النطاق الاساسي) | تبديل مرافق | مرافقة طبية عند العودة |
|---|---|---|---|
| الهدف | ضم مرافق اضافي اثناء العلاج | استبدال المرافق القائم بآخر | مرافقة طبية متخصصة لرحلة العودة |
| توقيت التقديم | اثناء العلاج | اثناء العلاج | عند العودة او قبيلها |
| الوثيقة الاساسية | تقرير طبي + جواز المرافق | جواز المرافق الجديد فقط | تقرير طبي فقط |
| اشتراط الموافقة السارية | نعم | نعم | لا يذكر صراحة |
| اشتراط القرابة والسن | لا يذكر | نعم (18-65، قرابة) | لا يذكر |
| اشتراط صحة المرافق | لا يذكر | نعم | يستبدل بشرط طبي للمريض |
| اشتراط دواء الامراض المزمنة (شهرين) | لا يذكر | نعم | لا يذكر |
| published_days | 18 | 2 | 18 |
| published_extra_minutes | 80 | 45 | 75 |
| الرسوم | مجانية | مجانية | مجانية |
| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة |

مصادر بيانات التبديل: [QA-REPLACE-COMPANION#p1:L31-L36] و[QA-REPLACE-COMPANION#p1:L43-L43]
مصادر بيانات المرافقة الطبية: [QA-MEDICAL-ESCORT#p1:L31-L31] و[QA-MEDICAL-ESCORT#p1:L38-L38]

### نقاط تمييز جوهرية
- اضافة vs تبديل: الاضافة لا تستلزم سن المرافق ولا درجة قرابته ولا توفير دوائه؛ وتطلب تقريرا طبيا اضافيا لا تطلبه بطاقة التبديل. الاضافة تستغرق 18 يوما بينما التبديل يستغرق يومين فقط.
- اضافة vs مرافقة طبية عند العودة: كلتاهما تطلب تقريرا طبيا واوقاتهما متقاربة (18 يوم)، لكن الاضافة تطلب جواز المرافق ايضا وتشترط الموافقة السارية، بينما المرافقة الطبية تشترط ان تستدعي الحالة المرضية مرافقة طبية ولا تذكر الموافقة.
- تعويض النفقات خدمة مستقلة تاتي بعد انتهاء العلاج والعودة وتشترط التصديق الدبلوماسي على الفواتير.

---

## 6. حدود الادلة وما لم تجب عنه الوثائق

### 6.1 مدخلات غير متاحة (unknown_inputs - لم تتغير)
| الحقل | القيمة |
|---|---|
| patient_identity | null |
| companion_identity | null |
| age | null |
| relationship | null |
| health | null |
| approval | null |
| expense_records | null |

### 6.2 حدود بطاقة الاضافة تحديدا
- published_min_age و published_max_age و published_chronic_medication_months جميعها null لان بطاقة QA-ADD-COMPANION لا تذكرها [QA-ADD-COMPANION#p1:L31-L32]. هذا لا يثبت اعفاء.
- الاشتراط الوحيد المنشور هو وجود موافقة علاج سارية [QA-ADD-COMPANION#p1:L32-L32]. لا تذكر البطاقة اشتراطات اضافية للمرافق.
- قناة رقمية غير مكتملة: قد يستلزم التواصل عبر الهاتف او البريد الالكتروني.

### 6.3 تناقض داخلي في بطاقة المرافقة الطبية
بطاقة QA-MEDICAL-ESCORT تذكر في نص هدفها عبارة تبديل مرافق المريض [QA-MEDICAL-ESCORT#p1:L25-L25] بينما عنوانها يقول مرافقة طبية عند العودة [QA-MEDICAL-ESCORT#p1:L20-L20]. هذا تناقض داخلي في النص المستخرج يجب مراجعته مع المصدر الرسمي.

### 6.4 ما لا تؤكده الوثائق المتاحة
- اجراءات الحالات الطارئة او استثناءات الموافقة.
- التفاصيل المالية لمبالغ التعويض او سقفها.
- اليات الاستئناف عند رفض الطلب.
- ما اذا كانت بطاقة الاضافة تسري على مريض سبق ان صدرت بحقه موافقة بدون مرافق اصلا او على اضافة ثانٍ بجانب مرافق قائم.

---

## 7. جهة التواصل المشتركة
جميع الخدمات الاربع تدرج نفس بيانات التواصل:
هاتف: 97433559950+ | بريد: mrta@moph.gov.qa
[QA-ADD-COMPANION#p1:L36-L37] | [QA-OVERSEAS-REIMBURSE#p1:L42-L43] | [QA-REPLACE-COMPANION#p1:L40-L41] | [QA-MEDICAL-ESCORT#p1:L35-L36]

```
