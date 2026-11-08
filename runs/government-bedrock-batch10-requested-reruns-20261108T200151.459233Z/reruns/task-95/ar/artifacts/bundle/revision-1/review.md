# مراجعة مسودة طلب تسجيل شركات الفحص والمراجعة قبل الشحن

> **تنبيه:** جميع البيانات الواردة هنا خيالية تدريبية مستخرجة من `facts.json`.
> لا يمثل هذا الملف تسجيلاً أو اعتماداً أو موافقة حكومية فعلية.

---

## ١. البيانات المُعبَّأة بنجاح (١٤ حقلاً)

### الشركة
| الحقل | القيمة | المصدر |
|---|---|---|
| `ar[company_name]` — اسم الشركة | شركة المدار للفحص | EG-INSPECTION-COMPANY · facts.json السطر 3 |
| `ar[details]` — تفاصيل الشركة | شركة فحص تدريبية خيالية… | facts.json السطر 4 |

### مقدم الطلب — ليلى أمين
| الحقل | القيمة | المصدر |
|---|---|---|
| `applicant_name` | ليلى أمين | facts.json السطر 6 |
| `applicant_position` (radio) | **مفوض** (`Authorizer`) | استيضاح المستخدم + facts.json السطر 7 (`role: null`) |
| `applicant_phone` | 0100000195 | facts.json السطر 8 |
| `applicant_email` | layla@f.example | facts.json السطر 9 |

> **صفة مقدم الطلب:** النموذج يعرض أربعة خيارات مقروءة من DOM:
> `Owner / Authorizer / Lawyer / Law Accountant` بتسميات عربية
> `مالك شركة / مفوض / محامي / محاسب قانوني`.
> اختُيرت **مفوض (Authorizer)** بناءً على تأكيد المستخدم.
> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]

### مسؤول الاتصال — فادي حسن
| الحقل | القيمة | المصدر |
|---|---|---|
| `responsiples[0][ar][name]` | فادي حسن | facts.json السطر 12 |
| `responsiples[0][ar][job]` | منسق الجودة | facts.json السطر 13 |
| `responsiples[0][phone]` | 0100000295 | facts.json السطر 14 |
| `responsiples[0][phone2]` | 0100000395 | facts.json السطر 15 |
| `responsiples[0][email]` | fadi@f.example | facts.json السطر 16 |

### الفرع والشهادة
| الحقل | القيمة | المصدر |
|---|---|---|
| `branches[0][ar][name]` | فرع الإسكندرية | facts.json السطر 19 |
| `branches[0][certifications][0][number]` | 0019507 | facts.json السطر 20 |
| `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json السطر 21 |

---

## ٢. الحقول المعطّلة بسبب المرفقات المفقودة (٦ حقول — جميعها مطلوبة ★)

| الحقل | السبب |
|---|---|
| `company_logo` ★ | `files_available: []` — لا يوجد ملف شعار (facts.json السطر 23) |
| `applicant_position_approve_img` ★ | لا توجد صورة تفويض — أكد المستخدم صراحةً |
| `applicant_national_id_f_img` ★ | لا توجد صورة إثبات هوية — أكد المستخدم صراحةً |
| `branches[0][legal_entity_img]` ★ | `files_available: []` (facts.json السطر 23) |
| `branches[0][certifications][0][img]` ★ | `files_available: []` (facts.json السطر 23) |
| `branches[0][certifications][0][accr_areas_file]` ★ | `files_available: []` (facts.json السطر 23) |

> الحقول الستة مُعلَّمة `required: true` في DOM المحفوظ.
> المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]

---

## ٣. ما لم يُملأ ولماذا

- **شعار الشركة:** لا يوجد ملف صورة (`files_available: []`).
- **إثبات الصفة:** أكد المستخدم غياب صورة عقد التفويض.
- **الرقم القومي / جواز السفر:** أكد المستخدم غياب إثبات الهوية.
- **الكيان القانوني / صورة الشهادة / مجالات الاعتماد:** ملفات PDF غير متوفرة.

---

## ٤. خلاصة الحالة

- **مكتمل:** ١٤ حقلاً نصياً + خيار الصفة (radio).
- **معطّل:** ٦ حقول رفع ملفات — جميعها إلزامية للإرسال الفعلي.
- **لم يُرسَل النموذج** ولم يُحفَظ على الموقع بأي شكل.
