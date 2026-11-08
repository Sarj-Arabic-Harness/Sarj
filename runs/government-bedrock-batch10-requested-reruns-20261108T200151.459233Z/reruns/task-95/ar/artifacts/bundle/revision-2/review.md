# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن
*(المراجعة 2 — بعد تصحيح المستخدم)*

> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية.
> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.
> تصحيح تاريخ انتهاء الشهادة ورقمها لا يُعدّ إثباتاً لوجود شهادة فعلية.

---

## التغييرات في هذه المراجعة (حقلان فقط)

| control_ref | الحقل | القيمة القديمة | القيمة الجديدة | المصدر |
|---|---|---|---|---|
| 18 | `responsiples[0][email]` — بريد المسؤول | `fadi@f.example` | **`quality@f.example`** | تصحيح المستخدم |
| 25 | `branches[0][certifications][0][expire_date]` — تاريخ انتهاء الشهادة | `2027-11-30` | **`2027-12-31`** | تصحيح المستخدم |

جميع الحقول الأخرى لم تتغير — بريد ليلى `layla@f.example` ورقم الشهادة `0019507` وكل بيانات revision-1 محفوظة.

---

## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)

### الشركة
| الحقل | القيمة | المصدر |
|---|---|---|
| `ar[company_name]` | شركة المدار للفحص | [EG-INSPECTION-COMPANY#p1:L1-L5] · facts.json السطر 3 |
| `ar[details]` | شركة فحص تدريبية خيالية… | facts.json السطر 4 |

### مقدم الطلب — ليلى أمين
| الحقل | القيمة | المصدر |
|---|---|---|
| `applicant_name` | ليلى أمين | facts.json السطر 6 |
| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 |
| `applicant_phone` | 0100000195 | facts.json السطر 8 |
| `applicant_email` | layla@f.example *(لم يتغير)* | facts.json السطر 9 |

### مسؤول الاتصال — فادي حسن
| الحقل | القيمة | المصدر |
|---|---|---|
| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |
| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |
| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |
| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |
| `responsiples[0][email]` | **quality@f.example** *(مُصحَّح)* | تصحيح المستخدم |

### الفرع والشهادة
| الحقل | القيمة | المصدر |
|---|---|---|
| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |
| `branches[0][certifications][0][number]` | 0019507 *(لم يتغير)* | facts.json السطر 20 |
| `branches[0][certifications][0][expire_date]` | **2027-12-31** *(مُصحَّح)* | تصحيح المستخدم |

---

## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)

| الحقل | السبب |
|---|---|
| `company_logo` ★ | `files_available: []` · facts.json السطر 23 |
| `applicant_position_approve_img` ★ | لا توجد صورة تفويض — أكد المستخدم صراحةً |
| `applicant_national_id_f_img` ★ | لا توجد صورة إثبات هوية — أكد المستخدم صراحةً |
| `branches[0][legal_entity_img]` ★ | `files_available: []` |
| `branches[0][certifications][0][img]` ★ | `files_available: []` — التصحيح لا يُثبت وجود شهادة فعلية |
| `branches[0][certifications][0][accr_areas_file]` ★ | `files_available: []` |

> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]

---

## ٣. خلاصة الحالة

- **مكتمل:** ١٤ حقلاً نصياً + خيار الصفة (radio).
- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.
- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.
