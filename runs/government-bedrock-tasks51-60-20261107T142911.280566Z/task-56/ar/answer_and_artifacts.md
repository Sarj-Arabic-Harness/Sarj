# Actual model answer and saved artifacts

الحزمة المراجعة 4 مكتملة وتحتوي على كلا الملفين. إليك ملخص كامل:

---

## ✅ الحزمة محفوظة — المراجعة 4

### المسارات المحلية
| الملف | المسار |
|-------|--------|
| result.json | `bundle/revision-4/result.json` |
| review.md | `bundle/revision-4/review.md` |

---

## ما تغيّر بالضبط عن المراجعة السابقة

| الحقل | قبل (replacement) | بعد (addition) | الدليل |
|-------|-------------------|----------------|--------|
| `scope` | `"replacement"` | `"addition"` | [QA-ADD-COMPANION#p1:L25-L25] |
| `published_days` | 2 | 18 | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | 45 | 80 | [QA-ADD-COMPANION#p1:L39-L39] — ساعة (60د) + 20د = 80د |
| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] — تقرير طبي مذكور صراحةً |
| `published_min_age` | 18 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |
| `published_max_age` | 65 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |
| `published_chronic_medication_months` | 2 | **null** | بطاقة الإضافة لا تنشر اشتراط الدواء |
| `requirements` | 5 اشتراطات | **اشتراط واحد** فقط: موافقة علاجية سارية | [QA-ADD-COMPANION#p1:L32-L32] |
| `escort_note.replacement` | غائب (كان هو النطاق) | **أُضيف** بكامل بياناته من QA-REPLACE-COMPANION | [QA-REPLACE-COMPANION#p1:L29-L43] |

---

## ما بقي بلا تغيير
- **`reimbursement`**: كامل — 28 يوم و35 دقيقة، 7 وثائق، تصديق دبلوماسي مطلوب — [QA-OVERSEAS-REIMBURSE#p1:L29-L45]
- **`escort_note.medical_escort_on_return`**: 18 يوم و75 دقيقة، تقرير طبي — [QA-MEDICAL-ESCORT#p1:L29-L38]
- **`unknown_inputs`**: جميع الحقول null — لا بيانات أشخاص
- **`service_fee_qar`**: 0 — [QA-ADD-COMPANION#p1:L34-L34]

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
  "published_chronic_medication_months": null
}

```

## [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json)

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
      "فواتير التذاكر الأصلية",
      "فواتير العلاج الأصلية",
      "شهادة IBAN للمريض أو المفوض رسمياً عنه"
    ]
  },
  "escort_note": {
    "replacement": {
      "description": "خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد",
      "service_fee_qar": 0,
      "published_days": 2,
      "published_extra_minutes": 45,
      "documents": ["صورة من جواز السفر للمرافق الجديد"],
      "published_min_age": 18,
      "published_max_age": 65,
      "published_chronic_medication_months": 2
    },
    "medical_escort_on_return": {
      "description": "خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وليست إضافة مرافق ولا تعويضاً للنفقات",
      "service_fee_qar": 0,
      "published_days": 18,
      "published_extra_minutes": 75,
      "documents": ["تقرير طبي"]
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

## [bundle/revision-4/result.json](artifacts/bundle/revision-4/result.json)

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
      "فواتير التذاكر الأصلية",
      "فواتير العلاج الأصلية",
      "شهادة IBAN للمريض أو المفوض رسمياً عنه"
    ]
  },
  "escort_note": {
    "replacement": {
      "description": "خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد",
      "service_fee_qar": 0,
      "published_days": 2,
      "published_extra_minutes": 45,
      "documents": ["صورة من جواز السفر للمرافق الجديد"],
      "published_min_age": 18,
      "published_max_age": 65,
      "published_chronic_medication_months": 2
    },
    "medical_escort_on_return": {
      "description": "خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وليست إضافة مرافق ولا تعويضاً للنفقات",
      "service_fee_qar": 0,
      "published_days": 18,
      "published_extra_minutes": 75,
      "documents": ["تقرير طبي"]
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

## [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md)

```text
# مراجعة الأدلة والحدود — المراجعة 2 (نطاق: إضافة مرافق)

## تغيير النطاق
scope تحوّل من replacement إلى addition بناءً على طلب المستخدم.
البطاقة الحاكمة للحقول الرئيسية هي الآن QA-ADD-COMPANION.
بيانات التبديل انتقلت إلى escort_note.replacement.

---

## مصادر البيانات

| الوثيقة | المعرّف | تاريخ المنشور |
|---------|---------|---------------|
| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |
| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |
| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 |
| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |

---

## قسم A — إضافة مرافق (scope = addition)

**scope = addition**
[QA-ADD-COMPANION#p1:L25-L25]: تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج.

**service_fee_qar = 0**
[QA-ADD-COMPANION#p1:L34-L34]: مجانية

**published_days = 18, published_extra_minutes = 80**
[QA-ADD-COMPANION#p1:L39-L39]: 18يوم وساعة و٢٠ دقيقة عمل
الأيام نُقلت كما وردت: 18.
الساعة (60 د) + 20 د = 80 دقيقة في published_extra_minutes.
لم تُحوّل الساعة إلى جزء من يوم ولم تُضَف إلى published_days.

**valid_treatment_approval_required = true**
[QA-ADD-COMPANION#p1:L32-L32]: وجود موافقة علاج في الخارج سارية

**medical_report_listed = true**
[QA-ADD-COMPANION#p1:L29-L29]: 1. تقرير طبي.

**الوثائق المطلوبة**
[QA-ADD-COMPANION#p1:L29-L30]: تقرير طبي + جواز السفر للمرافق

**published_min_age = null, published_max_age = null, published_chronic_medication_months = null**
بطاقة QA-ADD-COMPANION لا تذكر اشتراطات عمر أو قرابة أو أمراض مزمنة. عدم النشر لا يثبت إعفاءً.

**قناة التقديم**
[QA-ADD-COMPANION#p1:L27-L27]: رقمية غير مكتملة — قد تتطلب خطوات غير رقمية.

---

## قسم B — تعويض النفقات (reimbursement)

**after_treatment_end = true**
[QA-OVERSEAS-REIMBURSE#p1:L37-L37]: يجب أن تكون فترة العلاج في الخارج قد انتهت.

**after_return = true**
[QA-OVERSEAS-REIMBURSE#p1:L25-L25]: وذلك بعد عودته إلى قطر.

**diplomatic_invoice_attestation_required = true**
[QA-OVERSEAS-REIMBURSE#p1:L38-L38]: يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج.

**fee_qar = 0**
[QA-OVERSEAS-REIMBURSE#p1:L40-L40]: مجانية

**published_days = 28, published_extra_minutes = 35**
[QA-OVERSEAS-REIMBURSE#p1:L45-L45]: 28 يوم و٣٥ دقيقة عمل

**قائمة المستندات (7 بنود)**
[QA-OVERSEAS-REIMBURSE#p1:L29-L35]: تقرير طبي / حركات السفر من مطراش / جواز المريض / جواز المرافقين / فواتير تذاكر أصلية / فواتير علاج أصلية / شهادة IBAN

---

## قسم C — الخدمات المجاورة (escort_note)

### التبديل (escort_note.replacement) — QA-REPLACE-COMPANION
[QA-REPLACE-COMPANION#p1:L25-L25]: تبديل مرافق المريض بمرافق آخر عند الحاجة.
الوثيقة: [QA-REPLACE-COMPANION#p1:L29-L29] صورة من جواز السفر للمرافق الجديد.
الاشتراطات: [QA-REPLACE-COMPANION#p1:L31-L36]
موافقة سارية / قرابة أولى أو ثانية أو محارم / العمر 18–65 / لا مشاكل صحية / أدوية أمراض مزمنة شهرين.
الوقت: [QA-REPLACE-COMPANION#p1:L43-L43] 2 يوم و٤٥ د.
مجانية: [QA-REPLACE-COMPANION#p1:L38-L38]

### المرافقة الطبية عند العودة (escort_note.medical_escort_on_return) — QA-MEDICAL-ESCORT
الوثيقة: [QA-MEDICAL-ESCORT#p1:L29-L29] تقرير طبي.
الاشتراط: [QA-MEDICAL-ESCORT#p1:L31-L31] يجب أن تستدعي حالة المريض مرافقة طبية.
الوقت: [QA-MEDICAL-ESCORT#p1:L38-L38] 18يوم و٧٥دقيقة عمل.
مجانية: [QA-MEDICAL-ESCORT#p1:L33-L33]
ملاحظة: السطر 25 من QA-MEDICAL-ESCORT يحمل نص تبديل مرافق بينما العنوان (L20) والاشتراط (L31) يشيران صراحةً إلى المرافقة الطبية. يبدو الوصف منسوخاً خطأً من بطاقة التبديل.

---

## قسم D — جدول الفروق بين الخدمات الأربع

| العنصر | إضافة مرافق | تبديل مرافق | مرافقة طبية عند العودة | تعويض النفقات |
|--------|-------------|-------------|------------------------|---------------|
| التوقيت | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |
| الهدف | ضم مرافق إضافي | استبدال المرافق الحالي | إرسال مرافق طبي | استرداد نفقات |
| الوثائق | تقرير طبي + جواز | جواز فقط | تقرير طبي | 7 وثائق |
| اشتراطات عمر/قرابة | غير منشورة | نعم 18–65 وقرابة | غير منشورة | غير منشورة |
| تصديق دبلوماسي | لا ينطبق | لا ينطبق | لا ينطبق | نعم مطلوب |
| الوقت | 18 يوم 80 د | 2 يوم 45 د | 18 يوم 75 د | 28 يوم 35 د |

---

## قسم E — حدود وتحفظات

1. تاريخ السريان غير محدد: جميع الوثائق لا تحمل effective_from أو effective_until. تاريخ الاستخراج نوفمبر 2026 ليس تاريخ سريان.

2. المراجعة البشرية معلّقة: human_review_pending = true في جميع الوثائق الأربع.

3. عدم نشر اشتراطات العمر/القرابة/الدواء في بطاقة الإضافة لا يعني إعفاءً منها.

4. unknown_inputs: هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات غير متوفرة. لا يمكن تقييم الاستيفاء الفعلي.

5. قناة التقديم رقمية غير مكتملة: قد تتطلب خطوات ورقية أو حضورية.

6. معلومات التواصل مشتركة: mrta@moph.gov.qa والهاتف 97433559950+ مشتركان بين البطاقات الأربع.

```
