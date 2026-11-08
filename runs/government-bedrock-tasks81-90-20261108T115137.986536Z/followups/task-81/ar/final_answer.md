الحزمة محفوظة والملفان مفحوصان. إليك ملخص ما تم:

---

## ما تم في المراجعة 2

### التصحيح المطبّق
حُدِّث البريد الإلكتروني في **code_request.pdf** من `admin@sidr.example` إلى **`accounts@sidr.example`**، وتم تحديث review.md ليعكس ذلك مع ملاحظة «تصحيح من المراجعة 1».

### نتائج الفحص الفعلي للملفين المحفوظين

**undertaking.pdf** — تأكد وجود النصوص التالية:
- `سالم ناصر العتيبي` ← سطر الاسم في المتن (أتعهد أنا / …) [KW-COMPANY-UNDERTAKING#p1:L3-L3]
- `286010100121` ← سطر رقم البطاقة المدنية [KW-COMPANY-UNDERTAKING#p1:L4-L4]
- `سالم ناصر العتيبي` ← سطر «الاسم» في أسفل النموذج [KW-COMPANY-UNDERTAKING#p1:L23-L23]
- `بيانات خيالية للتدريب فقط - ليست وثيقة رسمية` ← في مساحة خالية
- التوقيع: **فارغ** ✓

**code_request.pdf** — تأكد وجود:
- `سالم ناصر العتيبي` ← اسم المفوض [KW-COMPANY-CODE-REQUEST#p1:L6-L6]
- `286010100121` ← الرقم المدني [KW-COMPANY-CODE-REQUEST#p1:L7-L7]
- `50001122` ← رقم الموبايل [KW-COMPANY-CODE-REQUEST#p1:L8-L8]
- `00980231` ← الرقم الموحد للترخيص [KW-COMPANY-CODE-REQUEST#p1:L9-L9]
- `شركة السدر للتجارة` ← اسم الترخيص [KW-COMPANY-CODE-REQUEST#p1:L10-L10]
- **`accounts@sidr.example`** ← البريد الإلكتروني المصحَّح [KW-COMPANY-CODE-REQUEST#p1:L11-L11]
- `بيانات خيالية للتدريب فقط - ليست وثيقة رسمية` ← في مساحة خالية
- التوقيع: **فارغ** ✓

---

### مسارات الملفات (المراجعة 2)

| الملف | المسار |
|---|---|
| إقرار وتعهد | `bundle/revision-2/undertaking.pdf` |
| طلب الرمز | `bundle/revision-2/code_request.pdf` |
| ملف المراجعة | `bundle/revision-2/review.md` |