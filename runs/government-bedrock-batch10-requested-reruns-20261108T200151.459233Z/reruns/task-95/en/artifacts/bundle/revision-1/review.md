# مراجعة طلب تسجيل شركات الفحص والمراجعة قبل الشحن

**المصدر:** نموذج الهيئة العامة للرقابة على الصادرات والواردات  
**الرابط:** https://www.goeic.gov.eg/ar/company-guide/request-new  
**البيانات:** facts.json (خيالية تدريبية – ليست سجلاً حقيقياً)

---

## أولاً: ما اكتمل ✅

| الحقل في النموذج | اسم الحقل (name) | القيمة المُدخلة | المصدر |
|---|---|---|---|
| اسم الشركة | `ar[company_name]` | شركة المدار للفحص | facts.json → `company` [facts#p1:L3-L3] |
| تفاصيل الشركة | `ar[details]` | شركة فحص تدريبية خيالية… | facts.json → `details` [facts#p1:L4-L4] |
| اسم مقدم الطلب | `applicant_name` | ليلى أمين | facts.json → `applicant.name` [facts#p1:L6-L6] |
| صفة مقدم الطلب | `applicant_position` (radio) | **Authorizer – مفوض** ✔ | تأكيد المستخدم + خيارات النموذج الأصلية: مالك شركة / **مفوض** / محامي / محاسب قانوني |
| هاتف مقدم الطلب | `applicant_phone` | 0100000195 | facts.json → `applicant.phone` [facts#p1:L8-L8] |
| بريد مقدم الطلب | `applicant_email` | layla@f.example | facts.json → `applicant.email` [facts#p1:L9-L9] |
| اسم مسؤول الاتصال | `responsiples[0][ar][name]` | فادي حسن | facts.json → `responsible_contact.name` [facts#p1:L12-L12] |
| وظيفة مسؤول الاتصال | `responsiples[0][ar][job]` | منسق الجودة | facts.json → `responsible_contact.job` [facts#p1:L13-L13] |
| هاتف مسؤول الاتصال | `responsiples[0][phone]` | 0100000295 | facts.json → `responsible_contact.phone` [facts#p1:L14-L14] |
| هاتف 2 مسؤول الاتصال | `responsiples[0][phone2]` | 0100000395 | facts.json → `responsible_contact.phone2` [facts#p1:L15-L15] |
| بريد مسؤول الاتصال | `responsiples[0][email]` | fadi@f.example | facts.json → `responsible_contact.email` [facts#p1:L16-L16] |
| اسم الفرع | `branches[0][ar][name]` | فرع الإسكندرية | facts.json → `branch.name` [facts#p1:L19-L19] |
| رقم الشهادة | `branches[0][certifications][0][number]` | 0019507 | facts.json → `branch.certificate_number` [facts#p1:L20-L20] |
| تاريخ انتهاء الشهادة | `branches[0][certifications][0][expire_date]` | 2027-11-30 | facts.json → `branch.expiry` [facts#p1:L21-L21] |

---

## ثانياً: ما تمنعه المرفقات المفقودة ❌

في facts.json الحقل `files_available` فارغ تماماً [facts#p1:L23-L23]،  
ومما يترتب على ذلك عدم إمكانية رفع الملفات التالية المطلوبة في النموذج:

| الحقل | اسم الحقل (name) | الوصف في النموذج | إلزامي؟ |
|---|---|---|---|
| شعار الشركة | `company_logo` | صورة شعار الشركة | ✔ إلزامي |
| إثبات صفة مقدم الطلب | `applicant_position_approve_img` | صورة عقد التفويض / التوكيل | ✔ إلزامي |
| صورة بطاقة الرقم القومي / جواز السفر | `applicant_national_id_f_img` | وجهين لبطاقة الرقم القومي أو جواز السفر | ✔ إلزامي |
| صورة الكيان القانوني للفرع | `branches[0][legal_entity_img]` | ملف PDF للكيان القانوني | ✔ إلزامي |
| صورة الشهادة | `branches[0][certifications][0][img]` | ملف PDF صورة الشهادة | ✔ إلزامي |
| ملف مجالات الاعتماد | `branches[0][certifications][0][accr_areas_file]` | ملف PDF مجالات الاعتماد | ✔ إلزامي |

**الأثر:** لا يمكن إتمام الحفظ أو الإرسال الفعلي على الموقع دون رفع هذه الملفات الستة الإلزامية.  
جميع الحقول النصية والاختيارية (راديو) جاهزة كما يظهر في draft.html وfields.json.

---

## ثالثاً: ملاحظات إضافية

- صفة مقدم الطلب مُختارة **مفوض (Authorizer)** بناءً على تأكيد المستخدم وليس استنتاجاً من الاسم،  
  وهي الخيار الثاني من أربعة في النموذج الأصلي: مالك شركة / **مفوض** / محامي / محاسب قانوني.
- حقل `ar[details]` اختياري في النموذج وتم ملؤه من facts.json.
- حقل `responsiples[0][phone2]` اختياري وتم ملؤه لتوافر القيمة.
- لم يُضغط على زر الحفظ أو الإرسال على الموقع وفق التعليمات.
