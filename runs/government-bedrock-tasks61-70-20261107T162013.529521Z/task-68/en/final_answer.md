الحزمة محفوظة. إليك ملخص ما تغيّر وما بقي:

---

## المراجعة 2 — ملخص التغييرات والثوابت

### ما تغيّر

**`scope`** ← `["reactivation"]` فقط، بإزالة `"registration"` [QA-KAWADER-REACTIVATE#p1:L25-L25]

**`review.md`** — أُعيدت كتابة الدليل بالكامل:
- المسار يبدأ الآن من **حساب معطّل موجود**، لا من التسجيل
- أُضيفت ملاحظة صريحة في الرأس تُحدد تغيير النطاق
- الفروع الثلاثة مفصّلة بوضوح:

| الفرع | السبب | الإجراء المطلوب |
|-------|-------|-----------------|
| أ | التعطيل بسبب الدراسة | إفادة بانتهاء الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29] |
| ب | نواقص في المرفقات | استكمالها (طبيعتها مجهولة حتى مراجعة الحساب) [QA-KAWADER-REACTIVATE#p1:L30-L30] |
| ج | تعذّر التواصل | التواصل مع الديوان مباشرةً [QA-KAWADER-REACTIVATE#p1:L35-L35] |

**`workflow.json`** — أُعيد هيكلة العقد:
- **N03_BRANCH** يُصرّح بأن السبب مجهول ويتفرع للأسباب الثلاثة
- **N04A / N04B / N04C** ثلاث عقد مستقلة، كلٌّ تعتمد على الفرع المناسب
- **N05** يجمع مخرجات الفروع الثلاثة (مراجعة الديوان)
- **N06** "التحقق من نشاط الحساب" — عقدة صريحة تُقيّد الترشح

### ما بقي بلا تغيير (محفوظ بموجب التعليمات)

| القيمة | المصدر |
|--------|--------|
| `registration_min_age: 18` | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `registration_max_age: 60` | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `maximum_nominations: 5` | [QA-KAWADER-APPLY#p1:L32-L32] |
| `application_documents_listed: false` | [QA-KAWADER-APPLY#p1:L28-L29] |
| `cancellation_reason_required: true` | [QA-KAWADER-CANCEL#p1:L30-L31] |
| جميع مفاتيح `unknown_inputs` بقيمة `null` | مجهولة من الوثائق |

### المسارات المحلية
```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```
