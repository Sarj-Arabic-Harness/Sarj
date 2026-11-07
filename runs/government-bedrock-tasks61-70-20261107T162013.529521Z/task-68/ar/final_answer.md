الحزمة محفوظة في المراجعة 2. إليك ملخص كامل لما تغيّر وما ثبت:

---

## ما تغيّر في المراجعة 2

### `result.json`
- **`scope`:** من `["registration", "reactivation"]` → `["reactivation"]` فقط
- **`_notes.scope_change_v2`:** تسجيل صريح بأن التسجيل محذوف من الدليل الموجَّه (محفوظ في المصادر للرجوع)
- **`registration_min/max_age_ref`:** المرجع نُقل إلى `QA-KAWADER-REACTIVATE#p1:L32` (نفس الأرقام 18–60 مؤكدة في وثيقة إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32])
- **`disabling_reason_branches`:** أضيفت ملاحظة تعدّد الفروع الثلاثة وإشارتها المصدرية

### `review.md`
- صار **المسار الرئيسي** هو إعادة التفعيل؛ حُذفت أقسام التسجيل الأول من الدليل الموجَّه
- أُضيف **جدول مقارنة** يوضح الفرق الجوهري بين التسجيل الأول وإعادة التفعيل
- **القسم 4** يعرض الفروع الثلاثة بوضوح مع ملاحظة أنها مستقلة وقد تتحقق معاً
- احتُفظت جميع المجهولات في جدول موحّد مع توضيح أن `disabling_reason` يُحدّد الفرع بعد معرفته

### `workflow.json`
- **حُذفت** عقد التسجيل الأول N03–N09 القديمة من المسار الفعّال
- **N01:** يرتكز الآن على اشتراطات إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L35]
- **N02:** نقطة تحديد السبب — مُدوَّن صراحةً أن السبب مجهول وأن الفروع قد تتحقق أكثر من واحد
- **N03A / N03B / N03C:** ثلاث عقد متوازية مستقلة، كل منها مشروط بفرعه فقط:
  - **N03A** — الدراسة → إفادة التوقف عن الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]
  - **N03B** — نواقص المرفقات → استكمالها [QA-KAWADER-REACTIVATE#p1:L30-L30]
  - **N03C** — تعذّر التواصل → التواصل مع الجهة [QA-KAWADER-REACTIVATE#p1:L35-L35]
- **N04:** يجمع نتائج الفروع الثلاثة ويقدّم الطلب رقمياً
- **N05:** الجهة تراجع وتُنشّط الحساب (1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]
- **N06:** التحقق من نشاط الحساب — **ربط صريح** بين إعادة التفعيل والترشح [QA-KAWADER-APPLY#p1:L31-L31]
- **N07–N09:** البحث والتحقق من الحد (< 5) والترشح
- **N10:** إلغاء اختياري كما كان

---

## ما ثبت بلا تغيير
| البند | القيمة | المرجع |
|-------|--------|--------|
| `registration_min_age` | 18 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `registration_max_age` | 60 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `maximum_nominations` | 5 | [QA-KAWADER-APPLY#p1:L32-L32] |
| `application_documents_listed` | false | [QA-KAWADER-APPLY#p1:L29-L29] |
| `cancellation_reason_required` | true | [QA-KAWADER-CANCEL#p1:L31-L31] |
| جميع المجهولات الأربعة | null | — |

---

## مسارات الحزمة المحلية
```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```
