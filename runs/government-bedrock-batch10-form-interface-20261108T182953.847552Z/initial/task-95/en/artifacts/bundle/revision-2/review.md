# مراجعة طلب تسجيل شركة الفحص والمراجعة قبل الشحن — نسخة معدّلة

> **تنبيه:** جميع البيانات أدناه خيالية تدريبية ولا تمثل شركة أو شخصاً حقيقياً.

---

## التصحيحات المُطبّقة في هذه النسخة

| الحقل | القيمة السابقة | القيمة الجديدة | ملاحظة |
|-------|-------------|-------------|--------|
| `responsiples[0][email]` | fadi@f.example | **quality@f.example** | تصحيح المستخدم |
| `branches[0][certifications][0][expire_date]` | 2027-11-30 | **2027-12-31** | تصحيح المستخدم |

**حقول لم تتغيّر (وفق التعليمات):**
- `applicant_email` لا يزال `layla@f.example`
- `branches[0][certifications][0][number]` لا يزال `0019507`
- جميع الحقول الأخرى كما هي

**تنبيه إضافي:** التصحيح لا يُعدّ إثباتاً لوجود شهادة فعلية.

---

## أولاً — ما اكتمل من الحقول النصية

| الحقل | القيمة المُدخلة | المصدر |
|-------|-----------------|--------|
| اسم الشركة (`ar[company_name]`) | شركة المدار للفحص | `facts.json` س٣ |
| تفاصيل الشركة (`ar[details]`) | شركة فحص تدريبية خيالية… | `facts.json` س٤ |
| اسم مقدم الطلب (`applicant_name`) | ليلى أمين | `facts.json` س٦ |
| صفة مقدم الطلب (`applicant_position`) | **مفوض** (`Authorizer`) | استيضاح المستخدم + [EG-INSPECTION-COMPANY#p1:L1-L269] |
| هاتف مقدم الطلب (`applicant_phone`) | 0100000195 | `facts.json` س٨ |
| بريد مقدم الطلب (`applicant_email`) | layla@f.example | `facts.json` س٩ |
| اسم المسؤول (`responsiples[0][ar][name]`) | فادي حسن | `facts.json` س١٢ |
| وظيفة المسؤول (`responsiples[0][ar][job]`) | منسق الجودة | `facts.json` س١٣ |
| هاتف المسؤول الأساسي (`responsiples[0][phone]`) | 0100000295 | `facts.json` س١٤ |
| هاتف المسؤول الاحتياطي (`responsiples[0][phone2]`) | 0100000395 | `facts.json` س١٥ |
| بريد المسؤول (`responsiples[0][email]`) | **quality@f.example** | تصحيح المستخدم |
| اسم الفرع (`branches[0][ar][name]`) | فرع الإسكندرية | `facts.json` س١٩ |
| رقم الشهادة (`branches[0][certifications][0][number]`) | 0019507 | `facts.json` س٢٠ |
| تاريخ انتهاء الشهادة (`branches[0][certifications][0][expire_date]`) | **2027-12-31** | تصحيح المستخدم |

---

## ثانياً — الحقول المعلّقة بسبب غياب المرفقات

| الحقل | الوصف | سبب التعليق |
|-------|--------|-------------|
| `company_logo` | شعار الشركة | لا يوجد ملف شعار |
| `applicant_position_approve_img` | إثبات الصفة (صورة التفويض) | أفاد المستخدم صراحةً بعدم وجودها |
| `applicant_national_id_f_img` | صورة الرقم القومي / جواز السفر | لا يوجد ملف |
| `branches[0][legal_entity_img]` | الكيان القانوني للفرع | لا يوجد ملف |
| `branches[0][certifications][0][img]` | صورة الشهادة (PDF) | لا يوجد ملف — التصحيح ليس إثباتاً لوجود شهادة |
| `branches[0][certifications][0][accr_areas_file]` | ملف مجالات الاعتماد (PDF) | لا يوجد ملف |

---

## ثالثاً — ملاحظات إضافية

- الخيارات الأصلية لحقل `applicant_position` مستقاة من DOM النموذج: `Owner / Authorizer / Lawyer / Law Accountant`
  — المصدر: [EG-INSPECTION-COMPANY#p1:L1-L269]
- الحقول المعلّقة (ملفات) **6 حقول** لا تزال تحتاج مرفقات قبل الإرسال.
- لم يُضغط زر الحفظ أو الإرسال على الموقع.
