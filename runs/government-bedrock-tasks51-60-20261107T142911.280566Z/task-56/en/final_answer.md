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
