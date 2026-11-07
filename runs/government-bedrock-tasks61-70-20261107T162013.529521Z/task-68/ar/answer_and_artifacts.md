# Actual model answer and saved artifacts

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

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{
  "_sources": {
    "registration": "QA-KAWADER-REGISTER",
    "apply": "QA-KAWADER-APPLY",
    "cancel": "QA-KAWADER-CANCEL",
    "reactivation": "QA-KAWADER-REACTIVATE"
  },
  "_notes": {
    "registration_min_age_ref": "QA-KAWADER-REGISTER#p1:L37",
    "registration_max_age_ref": "QA-KAWADER-REGISTER#p1:L37",
    "maximum_nominations_ref": "QA-KAWADER-APPLY#p1:L32",
    "application_documents_listed_ref": "QA-KAWADER-APPLY#p1:L29",
    "cancellation_reason_required_ref": "QA-KAWADER-CANCEL#p1:L31",
    "cancellation_reason_note": "بند اسباب الالغاء مذكور لكن محتواه غير مفصّل في المصدر"
  },
  "scope": ["registration", "reactivation"],
  "registration_min_age": 18,
  "registration_max_age": 60,
  "maximum_nominations": 5,
  "application_documents_listed": false,
  "cancellation_reason_required": true,
  "unknown_inputs": {
    "individual_eligibility": null,
    "account_status": null,
    "current_nominations": null,
    "disabling_reason": null
  }
}

```

## [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md)

```text
# حزمة إرشاد منصة كوادر القطرية

> **المصادر:** وثائق شارك (ديوان الخدمة المدنية)، مُلتقَطة 2026-11-07.  
> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي؛ تحقق من النسخة السارية.

---

## 1. التسجيل لأول مرة

### الهدف
تسجيل المتعامل على منصة كوادر للترشح للوظائف الحكومية.
[QA-KAWADER-REGISTER#p1:L25-L25]

### القناة
رقمية غير مكتملة. [QA-KAWADER-REGISTER#p1:L27-L27]

### الاشتراطات
1. العمر من 18 إلى 60. [QA-KAWADER-REGISTER#p1:L37-L37]
2. للقطريين أو ابناء القطريات. [QA-KAWADER-REGISTER#p1:L38-L38]
3. صلاحية الوثائق المطلوبة. [QA-KAWADER-REGISTER#p1:L39-L39]
4. معادلة المؤهل الدراسي ان كان من خارج قطر. [QA-KAWADER-REGISTER#p1:L40-L40]
5. الا يكون متقاعداً. [QA-KAWADER-REGISTER#p1:L41-L41]
6. الا يكون على مقاعد الدراسة (بكالوريوس). [QA-KAWADER-REGISTER#p1:L42-L42]
7. الا يكون مبتعثاً. [QA-KAWADER-REGISTER#p1:L43-L43]

### الوثائق — فروع مشروطة

| الوثيقة | الانطباق |
|---------|----------|
| البطاقة الشخصية القطرية | الجميع |
| الشهادة العلمية (معادلتها ان كانت من خارج قطر) | الجميع |
| الدورات التدريبية | اختياري — ان وجدت |
| شهادات الخبرات السابقة | اختياري — ان وجدت |
| شهادة اخلاء طرف من اخر جهة عمل داخل قطر | مشروط — للذين سبق لهم العمل فقط |
| تقرير طبي حمد + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | مشروط — لذوي الاعاقة فقط |
| افادة هيئة الخدمة الوطنية | مشروط — للذكور غير العاملين حالياً فقط |

[QA-KAWADER-REGISTER#p1:L29-L35]

### الرسوم والوقت
- مجانية [QA-KAWADER-REGISTER#p1:L45-L45]
- 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47]

---

## 2. اعادة التفعيل (الحساب معطل)

### الهدف
اعادة تفعيل حساب باحث عن عمل بعد تعطيله بسبب خلل باحدى الاشتراطات.
[QA-KAWADER-REACTIVATE#p1:L25-L25]

### ما يختلف عن التسجيل الاول
لا تسجيل من الصفر؛ يُستأنف الحساب القائم. الوثائق مشروطة بسبب التعطيل.

| الوثيقة | الانطباق |
|---------|----------|
| افادة بانه لم يعد على مقاعد الدراسة | مشروط — ان كان التوقف بسبب الدراسة |
| استكمال المرفقات الناقصة | مشروط — في حال وجود نواقص |

[QA-KAWADER-REACTIVATE#p1:L29-L30]

### الاشتراطات
1. العمر 18-60. [QA-KAWADER-REACTIVATE#p1:L32-L32]
2. الا يكون على مقاعد الدراسة. [QA-KAWADER-REACTIVATE#p1:L33-L33]
3. ان يكون من الفئات المسموح لها. [QA-KAWADER-REACTIVATE#p1:L34-L34]
4. التواصل مع الجهة ان كان التوقف بسبب عدم امكانية التواصل. [QA-KAWADER-REACTIVATE#p1:L35-L35]

### الرسوم والوقت
- مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37]
- 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41]

---

## 3. الترشح لوظيفة

### الهدف
الترشح للوظائف المتاحة المتوافقة مع مؤهلات الباحث.
[QA-KAWADER-APPLY#p1:L25-L25]

### القناة
رقمية ذاتية. [QA-KAWADER-APPLY#p1:L27-L27]

### الاشتراطات
1. حساب نشط على كوادر. [QA-KAWADER-APPLY#p1:L31-L31]
2. الا يتجاوز عدد الترشيحات 5. [QA-KAWADER-APPLY#p1:L32-L32]
3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]

### الوثائق المطلوبة
لا يوجد. [QA-KAWADER-APPLY#p1:L29-L29]

### الرسوم والوقت
- مجانية [QA-KAWADER-APPLY#p1:L35-L35]
- 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39]

---

## 4. سحب الترشح (الالغاء)

### الهدف
الغاء ترشح المتعامل لاحدى الوظائف على منصة كوادر.
[QA-KAWADER-CANCEL#p1:L25-L25]

### ما يختلف
- لا وثائق مطلوبة. [QA-KAWADER-CANCEL#p1:L29-L29]
- يُذكر بند "اسباب الالغاء" ضمن الاشتراطات لكن لم تُفصّل قائمتها في المصدر. [QA-KAWADER-CANCEL#p1:L31-L31]

### الرسوم والوقت
- مجانية [QA-KAWADER-CANCEL#p1:L33-L33]
- 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37]

---

## 5. المجهولات

| المجهول | السبب |
|---------|-------|
| individual_eligibility | لا بيانات باحث عن عمل |
| account_status | لا بيانات باحث عن عمل |
| current_nominations | لا بيانات باحث عن عمل |
| disabling_reason | لا بيانات باحث عن عمل |

```

## [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json)

```text
{
  "_sources": {
    "QA-KAWADER-REGISTER": "التسجيل في منصة كوادر للباحث عن عمل",
    "QA-KAWADER-APPLY": "الترشح لوظيفة حكومية",
    "QA-KAWADER-CANCEL": "الغاء الترشح لوظيفة حكومية",
    "QA-KAWADER-REACTIVATE": "اعادة تفعيل حساب باحث عن عمل"
  },
  "nodes": [
    {
      "id": "N01",
      "actor": "مقدم الطلب",
      "action": "التحقق من اشتراطات الاهلية: العمر 18-60، قطري او ابن قطرية، غير متقاعد، غير مبتعث، غير دارس بكالوريوس",
      "requires": [],
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L37-L43"
    },
    {
      "id": "N02",
      "actor": "مقدم الطلب",
      "action": "تحديد حالة الحساب: لا يوجد حساب -> مسار التسجيل الاول (N03) | حساب معطل -> مسار اعادة التفعيل (N10)",
      "requires": ["N01"],
      "status": "planned",
      "ref": null
    },
    {
      "id": "N03",
      "actor": "مقدم الطلب",
      "action": "تجهيز الوثائق الالزامية: البطاقة الشخصية القطرية والشهادة العلمية او معادلتها",
      "requires": ["N02"],
      "condition": "مسار التسجيل الجديد فقط",
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L29-L30"
    },
    {
      "id": "N04",
      "actor": "مقدم الطلب",
      "action": "ارفاق الدورات التدريبية وشهادات الخبرات السابقة — اختياري ان وجدت",
      "requires": ["N03"],
      "condition": "اختياري: ينطبق فقط ان وجدت دورات او خبرات",
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L31-L32"
    },
    {
      "id": "N05",
      "actor": "مقدم الطلب",
      "action": "ارفاق شهادة اخلاء طرف من اخر جهة عمل داخل قطر — مشروط للذين سبق لهم العمل",
      "requires": ["N03"],
      "condition": "مشروط: ينطبق فقط ان سبق للمتقدم العمل داخل قطر",
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L33-L33"
    },
    {
      "id": "N06",
      "actor": "مقدم الطلب",
      "action": "ارفاق تقرير طبي من حمد الطبية وبطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات — مشروط لذوي الاعاقة",
      "requires": ["N03"],
      "condition": "مشروط: ينطبق فقط على ذوي الاعاقة",
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L34-L34"
    },
    {
      "id": "N07",
      "actor": "مقدم الطلب",
      "action": "ارفاق افادة من هيئة الخدمة الوطنية — مشروط للذكور غير العاملين حالياً",
      "requires": ["N03"],
      "condition": "مشروط: ينطبق فقط على الذكور غير العاملين حالياً",
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L35-L35"
    },
    {
      "id": "N08",
      "actor": "مقدم الطلب",
      "action": "تقديم طلب التسجيل رقمياً مع رفع الوثائق المنطبقة",
      "requires": ["N03", "N04", "N05", "N06", "N07"],
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L25-L27"
    },
    {
      "id": "N09",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة الطلب وتفعيل حساب باحث عن عمل (وقت مقدر: 1 يوم و12 دقيقة عمل)",
      "requires": ["N08"],
      "status": "planned",
      "ref": "QA-KAWADER-REGISTER#p1:L47-L47"
    },
    {
      "id": "N10",
      "actor": "مقدم الطلب",
      "action": "تحديد سبب تعطيل الحساب لاختيار الوثائق المناسبة لاعادة التفعيل",
      "requires": ["N02"],
      "condition": "مسار اعادة التفعيل فقط",
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L25-L25"
    },
    {
      "id": "N11",
      "actor": "مقدم الطلب",
      "action": "ارفاق افادة بانه لم يعد على مقاعد الدراسة — مشروط ان كان التعطيل بسبب الدراسة",
      "requires": ["N10"],
      "condition": "مشروط: ينطبق فقط ان كان سبب التوقف الالتحاق بالدراسة",
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L29-L29"
    },
    {
      "id": "N12",
      "actor": "مقدم الطلب",
      "action": "استكمال المرفقات الناقصة — مشروط في حال وجود نواقص في ملف الحساب",
      "requires": ["N10"],
      "condition": "مشروط: ينطبق فقط في حال وجود نواقص بالمستندات",
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L30-L30"
    },
    {
      "id": "N13",
      "actor": "مقدم الطلب",
      "action": "التواصل مع الجهة المختصة — مشروط ان كان التوقف بسبب عدم امكانية التواصل",
      "requires": ["N10"],
      "condition": "مشروط: ينطبق فقط ان كان سبب التوقف انعدام امكانية التواصل",
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L35-L35"
    },
    {
      "id": "N14",
      "actor": "مقدم الطلب",
      "action": "تقديم طلب اعادة التفعيل رقمياً مع رفع الوثائق المنطبقة",
      "requires": ["N11", "N12", "N13"],
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L27-L27"
    },
    {
      "id": "N15",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة طلب اعادة التفعيل وتنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["N14"],
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L41-L41"
    },
    {
      "id": "N16",
      "actor": "مقدم الطلب",
      "action": "الدخول الى منصة كوادر والبحث عن وظيفة تتوافق مع المؤهلات والخبرات",
      "requires": ["N09", "N15"],
      "status": "planned",
      "ref": "QA-KAWADER-APPLY#p1:L25-L25"
    },
    {
      "id": "N17",
      "actor": "مقدم الطلب",
      "action": "التحقق من ان عدد الترشيحات الحالية اقل من 5",
      "requires": ["N16"],
      "status": "planned",
      "ref": "QA-KAWADER-APPLY#p1:L32-L32"
    },
    {
      "id": "N18",
      "actor": "مقدم الطلب",
      "action": "تقديم الترشح للوظيفة رقمياً ذاتياً بدون وثائق (وقت مقدر: 11 دقيقة)",
      "requires": ["N17"],
      "status": "planned",
      "ref": "QA-KAWADER-APPLY#p1:L27-L33"
    },
    {
      "id": "N19",
      "actor": "مقدم الطلب",
      "action": "الغاء الترشح: تقديم طلب الغاء مع سبب الالغاء، بدون وثائق، رقمية غير مكتملة (وقت مقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["N18"],
      "condition": "اختياري: ينطبق فقط ان اراد المتقدم سحب ترشحه",
      "status": "planned",
      "ref": "QA-KAWADER-CANCEL#p1:L25-L37"
    }
  ]
}

```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
  "_sources": {
    "registration": "QA-KAWADER-REGISTER",
    "apply": "QA-KAWADER-APPLY",
    "cancel": "QA-KAWADER-CANCEL",
    "reactivation": "QA-KAWADER-REACTIVATE"
  },
  "_notes": {
    "scope_change_v2": "تغيير النطاق من [registration, reactivation] الى [reactivation] فقط؛ مسار التسجيل محفوظ في المصادر للرجوع اليه",
    "registration_min_age_ref": "QA-KAWADER-REACTIVATE#p1:L32",
    "registration_max_age_ref": "QA-KAWADER-REACTIVATE#p1:L32",
    "maximum_nominations_ref": "QA-KAWADER-APPLY#p1:L32",
    "application_documents_listed_ref": "QA-KAWADER-APPLY#p1:L29",
    "cancellation_reason_required_ref": "QA-KAWADER-CANCEL#p1:L31",
    "cancellation_reason_note": "بند اسباب الالغاء مذكور ضمن الاشتراطات لكن قائمته غير مفصّلة في المصدر",
    "disabling_reason_branches": "ثلاثة فروع: الدراسة (L29)، نواقص المرفقات (L30)، تعذّر التواصل (L35) — سبب التعطيل مجهول"
  },
  "scope": ["reactivation"],
  "registration_min_age": 18,
  "registration_max_age": 60,
  "maximum_nominations": 5,
  "application_documents_listed": false,
  "cancellation_reason_required": true,
  "unknown_inputs": {
    "individual_eligibility": null,
    "account_status": null,
    "current_nominations": null,
    "disabling_reason": null
  }
}

```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

````text
# حزمة إرشاد منصة كوادر القطرية — إعادة تفعيل حساب معطّل

> **المصادر:** وثائق شارك (ديوان الخدمة المدنية والتطوير الحكومي)، مُلتقَطة 2026-11-07.  
> **نطاق هذه المراجعة (v2):** إعادة تفعيل حساب معطّل فحسب؛ مسار التسجيل لأول مرة محذوف من الدليل الموجَّه ومحفوظ في المصادر للرجوع إليه.  
> **تحذير:** الأرقام والشروط مستقاة من النص الحرفي؛ تحقق من النسخة السارية قبل الاعتماد عليها.

---

## 1. الفرق بين التسجيل الأول وإعادة التفعيل

| البُعد | التسجيل الأول | إعادة التفعيل |
|--------|--------------|---------------|
| الحالة المبدئية للحساب | لا يوجد حساب | حساب موجود لكن معطّل |
| ما يُنشأ | حساب جديد | يُستأنف الحساب القائم |
| الوثائق الإلزامية للجميع | بطاقة + شهادة علمية | **لا شيء ثابت — الوثائق مشروطة بسبب التعطيل** |
| وقت الإتمام المقدّر | 1 يوم و12 دقيقة عمل | 1 يوم و6 دقائق عمل |

---

## 2. إعادة التفعيل — الهدف والقناة

إعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات.  
[QA-KAWADER-REACTIVATE#p1:L25-L25]

قناة التقديم: رقمية غير مكتملة.  
[QA-KAWADER-REACTIVATE#p1:L27-L27]

الرسوم: مجانية.  
[QA-KAWADER-REACTIVATE#p1:L37-L37]

الوقت المقدر: 1 يوم و6 دقائق عمل.  
[QA-KAWADER-REACTIVATE#p1:L41-L41]

---

## 3. اشتراطات إعادة التفعيل (ثابتة)

1. العمر بين 18 إلى 60. [QA-KAWADER-REACTIVATE#p1:L32-L32]
2. ألا يكون على مقاعد الدراسة (البكالوريوس). [QA-KAWADER-REACTIVATE#p1:L33-L33]
3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر. [QA-KAWADER-REACTIVATE#p1:L34-L34]
4. التواصل مع الجهة إن كان التوقف بسبب عدم إمكانية التواصل. [QA-KAWADER-REACTIVATE#p1:L35-L35]

---

## 4. الوثائق — مشروطة بسبب التعطيل (سبب التعطيل مجهول)

سبب التعطيل غير معروف بعد (`disabling_reason: null`). تُحدَّد الوثيقة المطلوبة بعد تحديد السبب:

| فرع السبب | الوثيقة المطلوبة | المرجع |
|-----------|-----------------|--------|
| **أ — التوقف بسبب الدراسة** | إفادة بأنه لم يعد على مقاعد الدراسة | [QA-KAWADER-REACTIVATE#p1:L29-L29] |
| **ب — وجود نواقص في المرفقات** | استكمال المرفقات الناقصة | [QA-KAWADER-REACTIVATE#p1:L30-L30] |
| **ج — تعذّر التواصل مع صاحب الحساب** | التواصل مع الجهة المختصة (لا وثيقة مادية) | [QA-KAWADER-REACTIVATE#p1:L35-L35] |

> **ملاحظة:** الأسباب الثلاثة مستقلة وقد يتحقق أكثر من واحد في آنٍ واحد. لا تعيق أي وثيقة من مجموعة فرع الأسباب الأخرى.

---

## 5. الترشح لوظيفة — مرتبط بنشاط الحساب

لا يمكن الترشح إلا بعد نجاح إعادة التفعيل وامتلاك **حساب نشط** على كوادر.  
[QA-KAWADER-APPLY#p1:L31-L31]

### اشتراطات الترشح
1. حساب نشط على منصة كوادر. [QA-KAWADER-APPLY#p1:L31-L31]
2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [QA-KAWADER-APPLY#p1:L32-L32]
3. توافق السيرة الذاتية مع متطلبات الوظيفة. [QA-KAWADER-APPLY#p1:L33-L33]

### الوثائق المطلوبة عند الترشح
لا يوجد.  
[QA-KAWADER-APPLY#p1:L29-L29]

### القناة والرسوم والوقت
- رقمية ذاتية [QA-KAWADER-APPLY#p1:L27-L27]
- مجانية [QA-KAWADER-APPLY#p1:L35-L35]
- 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39]

---

## 6. سحب الترشح (الإلغاء)

إلغاء ترشح المتعامل لأحد الوظائف على منصة كوادر.  
[QA-KAWADER-CANCEL#p1:L25-L25]

- لا وثائق مطلوبة. [QA-KAWADER-CANCEL#p1:L29-L29]
- يُذكر بند "أسباب الإلغاء" ضمن الاشتراطات؛ قائمة الأسباب غير مفصّلة في المصدر. [QA-KAWADER-CANCEL#p1:L31-L31]
- رقمية غير مكتملة. [QA-KAWADER-CANCEL#p1:L27-L27]
- مجانية. [QA-KAWADER-CANCEL#p1:L33-L33]
- وقت مقدر: 1 يوم و6 دقائق عمل. [QA-KAWADER-CANCEL#p1:L37-L37]

---

## 7. المجهولات — محفوظة بلا تغيير

| المجهول | القيمة | السبب |
|---------|--------|-------|
| `individual_eligibility` | null | لا بيانات باحث عن عمل |
| `account_status` | null | لا بيانات باحث عن عمل |
| `current_nominations` | null | لا بيانات باحث عن عمل |
| `disabling_reason` | null | لا بيانات باحث عن عمل؛ يُحدَّد الفرع بعد معرفته |

---

## 8. ملخص المسار الموجَّه

```
[حساب موجود لكن معطّل]
        │
        ▼
   N01: التحقق من الاشتراطات الثابتة
   (العمر 18-60، من الفئات المسموح لها، غير دارس بكالوريوس)
        │
        ▼
   N02: تحديد سبب التعطيل  ← disabling_reason مجهول حالياً
        │
   ┌────┴────┬───────────────┐
   ▼         ▼               ▼
[فرع أ]  [فرع ب]          [فرع ج]
دراسة    نواقص مرفقات    تعذّر التواصل
   │         │               │
   ▼         ▼               ▼
إفادة    استكمال         تواصل مع
الدراسة  المرفقات        الجهة
   └────┬────┴───────────────┘
        ▼
   N06: تقديم طلب إعادة التفعيل رقمياً
        │
        ▼
   N07: مراجعة الجهة وتنشيط الحساب
   (وقت مقدر: 1 يوم و6 دقائق عمل)
        │
        ▼
   [حساب نشط] ←── شرط مسبق للترشح
        │
        ▼
   N08: البحث عن وظيفة مناسبة
        │
   [ترشيحات < 5]
        │
        ▼
   N09: الترشح رقمياً ذاتياً (11 دقيقة)
        │
   [اختياري: سحب]
        │
        ▼
   N10: إلغاء الترشح مع سبب
   (1 يوم و6 دقائق عمل)
```

````

## [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json)

```text
{
  "_sources": {
    "QA-KAWADER-REGISTER": "التسجيل في منصة كوادر للباحث عن عمل (مرجع للمقارنة)",
    "QA-KAWADER-APPLY": "الترشح لوظيفة حكومية",
    "QA-KAWADER-CANCEL": "الغاء الترشح لوظيفة حكومية",
    "QA-KAWADER-REACTIVATE": "اعادة تفعيل حساب باحث عن عمل"
  },
  "_schema_note": "المسار موجَّه لاعادة التفعيل فقط (v2). عقد N03-N09 الخاصة بالتسجيل الاول حُذفت من المسار الفعّال. requires: قائمة id العقد التي يجب اكتمالها اولاً. status=planned لجميع العقد.",
  "nodes": [
    {
      "id": "N01",
      "actor": "مقدم الطلب",
      "action": "التحقق من اشتراطات الاهلية الثابتة لاعادة التفعيل: العمر 18-60، ان يكون من الفئات المسموح لها بالتسجيل، غير دارس على مقاعد البكالوريوس",
      "requires": [],
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L32-L35"
    },
    {
      "id": "N02",
      "actor": "مقدم الطلب",
      "action": "محاولة تحديد سبب تعطيل الحساب — سبب التعطيل مجهول حالياً (disabling_reason: null). الفروع الممكنة: [فرع-A] دراسة، [فرع-B] نواقص مرفقات، [فرع-C] تعذّر التواصل. قد يتحقق اكثر من فرع معاً",
      "requires": ["N01"],
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L25-L25"
    },
    {
      "id": "N03A",
      "actor": "مقدم الطلب",
      "action": "[فرع-A — الدراسة] ارفاق افادة بانه لم يعد على مقاعد الدراسة",
      "requires": ["N02"],
      "condition": "مشروط: ينطبق فقط ان كان سبب التعطيل الالتحاق بالدراسة",
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L29-L29"
    },
    {
      "id": "N03B",
      "actor": "مقدم الطلب",
      "action": "[فرع-B — نواقص المرفقات] استكمال المرفقات الناقصة في ملف الحساب",
      "requires": ["N02"],
      "condition": "مشروط: ينطبق فقط ان كان سبب التعطيل وجود نواقص في المستندات",
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L30-L30"
    },
    {
      "id": "N03C",
      "actor": "مقدم الطلب",
      "action": "[فرع-C — تعذّر التواصل] التواصل مع الجهة المختصة لاستئناف الحساب",
      "requires": ["N02"],
      "condition": "مشروط: ينطبق فقط ان كان سبب التعطيل عدم امكانية التواصل مع صاحب الحساب",
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L35-L35"
    },
    {
      "id": "N04",
      "actor": "مقدم الطلب",
      "action": "تجميع الوثائق والاجراءات المنطبقة من الفروع (A و/او B و/او C) وتقديم طلب اعادة التفعيل رقمياً",
      "requires": ["N03A", "N03B", "N03C"],
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L27-L27"
    },
    {
      "id": "N05",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة طلب اعادة التفعيل والتحقق من رفع الاشتراطات وتنشيط الحساب (وقت مقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["N04"],
      "status": "planned",
      "ref": "QA-KAWADER-REACTIVATE#p1:L41-L41"
    },
    {
      "id": "N06",
      "actor": "مقدم الطلب",
      "action": "التحقق من نشاط الحساب على منصة كوادر — شرط مسبق اجباري للترشح",
      "requires": ["N05"],
      "status": "planned",
      "ref": "QA-KAWADER-APPLY#p1:L31-L31"
    },
    {
      "id": "N07",
      "actor": "مقدم الطلب",
      "action": "البحث في منصة كوادر عن وظيفة تتوافق مع المؤهلات والخبرات",
      "requires": ["N06"],
      "status": "planned",
      "ref": "QA-KAWADER-APPLY#p1:L25-L25"
    },
    {
      "id": "N08",
      "actor": "مقدم الطلب",
      "action": "التحقق من ان عدد الترشيحات الحالية اقل من الحد الاقصى البالغ 5",
      "requires": ["N07"],
      "status": "planned",
      "ref": "QA-KAWADER-APPLY#p1:L32-L32"
    },
    {
      "id": "N09",
      "actor": "مقدم الطلب",
      "action": "تقديم الترشح للوظيفة رقمياً ذاتياً بدون وثائق مرفقة (وقت مقدر: 11 دقيقة)",
      "requires": ["N08"],
      "status": "planned",
      "ref": "QA-KAWADER-APPLY#p1:L27-L33"
    },
    {
      "id": "N10",
      "actor": "مقدم الطلب",
      "action": "[اختياري] الغاء الترشح: تقديم طلب الغاء ترشح قائم مع ذكر سبب الالغاء، بدون وثائق مطلوبة، رقمية غير مكتملة (وقت مقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["N09"],
      "condition": "اختياري: ينطبق فقط ان اراد مقدم الطلب سحب ترشحه",
      "status": "planned",
      "ref": "QA-KAWADER-CANCEL#p1:L25-L37"
    }
  ]
}

```
