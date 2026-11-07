# Actual model answer and saved artifacts

تم الحفظ بنجاح. إليك ملخص التعديلات وما بقي ثابتاً:

---

## ما تغيَّر في المراجعة 2

### result.json
- **`scope`**: أصبح `["reactivation"]` فقط — التسجيل الأول خارج النطاق الآن [QA-KAWADER-REACTIVATE#p1:L25-L25]
- **`_sources` لحدود العمر**: محدَّثة لتشير إلى وثيقة إعادة التفعيل بدل التسجيل [QA-KAWADER-REACTIVATE#p1:L32-L32]
- **`_change_log`**: أُضيف لتوثيق الأثر

### review.md
- يتصدّر الآن **قسم إعادة التفعيل** بفروعه الثلاثة المفصَّلة
- **الفرع أ** (دراسة): وثيقة إفادة بعدم الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]
- **الفرع ب** (نواقص): استكمال المرفقات مع تنبيه أن التفاصيل مجهولة [QA-KAWADER-REACTIVATE#p1:L30-L30]
- **الفرع ج** (تواصل): لا وثيقة محددة في المصدر — إجراء مباشر [QA-KAWADER-REACTIVATE#p1:L35-L35]
- جدول المقارنة يعكس الفروع الثلاثة

### workflow.json
- **حُذفت** عقد `reg_*` السبعة
- **أُضيفت** `start_disabled_account` كنقطة دخول وحيدة
- **أُضيفت** ثلاث عقد فرعية متوازية مستقلة: `branch_a_prepare_study_doc` ، `branch_b_complete_attachments` ، `branch_c_contact_authority`
- **`reactivate_submit`** تتطلب كل فرع في `requires` — لكن `_note` يوضح أن فرعاً واحداً فقط ينفَّذ فعلياً حسب السبب
- **`apply_check_active`** تتطلب الآن `reactivate_await_result` فقط (بدل مسارين) — الربط بالنشاط محفوظ [QA-KAWADER-APPLY#p1:L31-L31]

---

## ما بقي ثابتاً بلا تغيير
| البند | القيمة | المصدر |
|-------|--------|--------|
| `registration_min_age` | 18 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `registration_max_age` | 60 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `maximum_nominations` | 5 | [QA-KAWADER-APPLY#p1:L32-L32] |
| `application_documents_listed` | false | [QA-KAWADER-APPLY#p1:L29-L29] |
| `cancellation_reason_required` | true | [QA-KAWADER-CANCEL#p1:L31-L31] |
| `unknown_inputs` (الأربعة) | null | — مجهولات محفوظة كما هي |

---

## المسارات المحلية
```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{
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
  },
  "_sources": {
    "registration_min_age": "QA-KAWADER-REGISTER#p1:L37-L37",
    "registration_max_age": "QA-KAWADER-REGISTER#p1:L37-L37",
    "maximum_nominations": "QA-KAWADER-APPLY#p1:L32-L32",
    "application_documents_listed": "QA-KAWADER-APPLY#p1:L29-L29",
    "cancellation_reason_required": "QA-KAWADER-CANCEL#p1:L31-L31",
    "reactivation_age_range": "QA-KAWADER-REACTIVATE#p1:L32-L32"
  }
}

```

## [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md)

```text
# حزمة إرشاد منصة كوادر القطرية

> المصدر: وثائق منصة شارك — ديوان الخدمة المدنية والتطوير الحكومي  
> تاريخ الالتقاط: 2026-11-07  
> ملاحظة: المراجعة البشرية المستقلة للوثائق لا تزال معلقة؛ تحقق من المصدر الرسمي قبل الاعتماد.

---

## أولاً: التسجيل لأول مرة في منصة كوادر

### الهدف
تسجيل المتعامل على منصة "كوادر" بغرض الترشح للوظائف الحكومية.

### قناة التقديم
رقمية غير مكتملة.

### الاشتراطات
1. **العمر**: من 18 إلى 60 سنة.
2. للقطريين أو أبناء القطريات.
3. صلاحية الوثائق المطلوبة.
4. معادلة المؤهل الدراسي إن كان من خارج قطر.
5. ألا يكون المتقدم متقاعداً.
6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس).
7. ألا يكون مبتعثاً.

### الوثائق المطلوبة
| # | الوثيقة | ملاحظة |
|---|---------|--------|
| 1 | البطاقة الشخصية القطرية | إلزامية للجميع |
| 2 | الشهادة العلمية | معادلة الشهادة إن كانت من خارج قطر |
| 3 | الدورات التدريبية | **إن وجدت** (غير إلزامية) |
| 4 | شهادات الخبرات السابقة | **إن وجدت** (غير إلزامية) |
| 5 | شهادة إخلاء طرف من آخر جهة عمل (داخل قطر) | **للذين سبق لهم العمل فقط** |
| 6 | تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة | **لذوي الإعاقة فقط** |
| 7 | إفادة من هيئة الخدمة الوطنية بغرض استكمال إجراءات التوظيف | **للمواطنين الذكور غير العاملين حالياً فقط** |

> ⚠️ **لا تُطلب جميع الوثائق من جميع المتقدمين** — المستندات 3–7 مشروطة بالوضع الفردي.

### الرسوم
مجانية.

### الوقت المقدر لإتمام الخدمة
1 يوم و12 دقيقة عمل.

---

## ثانياً: الترشح لوظيفة حكومية

### الهدف
الترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.

### قناة التقديم
رقمية ذاتية.

### الاشتراطات
1. **حساب نشط** على منصة كوادر (شرط أساسي).
2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**.
3. توافق السيرة الذاتية مع متطلبات الوظيفة.

### الوثائق المطلوبة
لا يوجد.

### الرسوم
مجانية.

### الوقت المقدر لإتمام الخدمة
11 دقيقة.

---

## ثالثاً: إعادة تفعيل الحساب المعطَّل

### متى يُطبَّق هذا المسار؟
عندما يكون الحساب **معطلاً** بسبب خلل في إحدى اشتراطات التسجيل الأصلية (مثلاً: الالتحاق بالدراسة، أو عدم إمكانية التواصل).

### الهدف
إعادة تفعيل حساب باحث عن عمل على منصة "كوادر" بعد تعطيله بسبب خلل بإحدى الاشتراطات.

### قناة التقديم
رقمية غير مكتملة.

### الاشتراطات
1. العمر بين 18 إلى 60.
2. ألا يكون على مقاعد الدراسة (البكالوريوس).
3. أن يكون من الفئات المسموح لها بالتسجيل في "كوادر".
4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب.

### الوثائق المطلوبة (مشروطة)
| # | الوثيقة | الشرط |
|---|---------|-------|
| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **إذا كان سبب التعطيل هو الدراسة** |
| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** |

> ⚠️ **الفرق الجوهري عن التسجيل الأول**: الوثائق مشروطة بسبب التعطيل المحدد، وليست مجموعة التسجيل الكاملة بالضرورة.

### الرسوم
مجانية.

### الوقت المقدر لإتمام الخدمة
1 يوم و6 دقائق عمل.

---

## رابعاً: سحب (إلغاء) الترشح

### الهدف
إلغاء ترشح المتعامل إلى أحد الوظائف على منصة "كوادر".

### قناة التقديم
رقمية غير مكتملة.

### الاشتراطات
أسباب الإلغاء مطلوبة (تُدرج عند التقديم).

> ⚠️ **تنبيه**: الوثيقة تذكر "أسباب الإلغاء" في خانة الاشتراطات دون تفصيل مسمياتها؛ يُستنتج أن ذكر السبب إلزامي لكن الأسباب المحددة غير مُدرجة في النص المتاح.

### الوثائق المطلوبة
لا يوجد.

### الرسوم
مجانية.

### الوقت المقدر لإتمام الخدمة
1 يوم و6 دقائق عمل.

---

## خامساً: جدول مقارنة المسارات

| البند | التسجيل الأول | إعادة التفعيل | الترشح | إلغاء الترشح |
|-------|--------------|--------------|--------|---------------|
| شرط العمر | 18–60 | 18–60 | لا يُذكر | لا يُذكر |
| حساب نشط مسبق | لا (الهدف إنشاؤه) | نعم (معطل) | نعم (نشط) | نعم (مع ترشح قائم) |
| وثائق إلزامية | بطاقة + شهادة علمية | حسب سبب التعطيل | لا يوجد | لا يوجد |
| الحد الأقصى للترشيحات | — | — | 5 | — |
| سبب الإجراء مطلوب | — | — | — | نعم |
| الرسوم | مجانية | مجانية | مجانية | مجانية |

---

## سادساً: المجهولات (بيانات غير متوفرة في الوثائق)

| المجهول | التفسير |
|---------|---------|
| `individual_eligibility` | تفاصيل "الفئات المسموح لها" لم تُحدَّد بدقة |
| `account_status` | حالة الحساب الفعلية (نشط/معطل/الأسباب الكاملة) غير متوفرة في الوثائق |
| `current_nominations` | عدد الترشيحات الحالية للباحث غير متوفر |
| `disabling_reason` | الأسباب الكاملة لتعطيل الحساب غير مُعددة |

---

## المراجع

- [QA-KAWADER-REGISTER#p1:L25-L44] — اشتراطات ووثائق التسجيل
- [QA-KAWADER-APPLY#p1:L25-L33] — اشتراطات الترشح والحد الأقصى
- [QA-KAWADER-REACTIVATE#p1:L25-L35] — إعادة التفعيل واشتراطاتها
- [QA-KAWADER-CANCEL#p1:L25-L37] — إلغاء الترشح واشتراطاته

```

## [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json)

```text
{
  "nodes": [
    {
      "id": "check_account",
      "actor": "باحث عن عمل",
      "action": "التحقق من وجود حساب مسبق على منصة كوادر",
      "requires": [],
      "status": "planned",
      "_note": "نقطة تفرع: حساب جديد → مسار التسجيل؛ حساب معطل → مسار إعادة التفعيل; حساب نشط → مسار الترشح"
    },
    {
      "id": "reg_verify_eligibility",
      "actor": "باحث عن عمل",
      "action": "التحقق من استيفاء اشتراطات التسجيل: العمر 18–60، قطري أو ابن قطرية، غير متقاعد، غير دارس (بكالوريوس)، غير مبتعث",
      "requires": ["check_account"],
      "status": "planned",
      "_branch": "new_account"
    },
    {
      "id": "reg_prepare_mandatory_docs",
      "actor": "باحث عن عمل",
      "action": "تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (ومعادلتها إن كانت من خارج قطر)",
      "requires": ["reg_verify_eligibility"],
      "status": "planned",
      "_branch": "new_account"
    },
    {
      "id": "reg_prepare_conditional_docs",
      "actor": "باحث عن عمل",
      "action": "تجهيز الوثائق المشروطة حسب الوضع: (أ) شهادة إخلاء طرف إن سبق له العمل داخل قطر — (ب) تقرير طبي وبطاقة عضوية إن كان من ذوي الإعاقة — (ج) إفادة هيئة الخدمة الوطنية إن كان ذكراً غير عامل — (د) الدورات التدريبية وشهادات الخبرة إن وجدت",
      "requires": ["reg_prepare_mandatory_docs"],
      "status": "planned",
      "_branch": "new_account",
      "_note": "كل بند مشروط مستقل — لا تُطلب هذه الوثائق جميعها من كل متقدم"
    },
    {
      "id": "reg_submit",
      "actor": "باحث عن عمل",
      "action": "تقديم طلب التسجيل رقمياً عبر منصة كوادر (قناة رقمية غير مكتملة)",
      "requires": ["reg_prepare_conditional_docs"],
      "status": "planned",
      "_branch": "new_account"
    },
    {
      "id": "reg_await_activation",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة الطلب وتفعيل الحساب (الوقت المقدر: 1 يوم و12 دقيقة عمل)",
      "requires": ["reg_submit"],
      "status": "planned",
      "_branch": "new_account"
    },
    {
      "id": "reactivate_identify_reason",
      "actor": "باحث عن عمل",
      "action": "تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم إمكانية التواصل / غيرها)",
      "requires": ["check_account"],
      "status": "planned",
      "_branch": "disabled_account"
    },
    {
      "id": "reactivate_prepare_docs",
      "actor": "باحث عن عمل",
      "action": "تجهيز الوثيقة المناسبة لسبب التعطيل: (أ) إفادة بعدم الدراسة إن كان السبب دراسياً — (ب) استكمال المرفقات الناقصة إن وجدت",
      "requires": ["reactivate_identify_reason"],
      "status": "planned",
      "_branch": "disabled_account",
      "_note": "وثائق مشروطة — تختلف باختلاف سبب التعطيل؛ تفاصيل الأسباب جزئياً غير مُدرجة في المصدر"
    },
    {
      "id": "reactivate_submit",
      "actor": "باحث عن عمل",
      "action": "تقديم طلب إعادة التفعيل رقمياً (قناة رقمية غير مكتملة)",
      "requires": ["reactivate_prepare_docs"],
      "status": "planned",
      "_branch": "disabled_account"
    },
    {
      "id": "reactivate_await_result",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (الوقت المقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["reactivate_submit"],
      "status": "planned",
      "_branch": "disabled_account"
    },
    {
      "id": "apply_check_active",
      "actor": "باحث عن عمل",
      "action": "التأكد من أن الحساب نشط وعدد الترشيحات الحالية أقل من 5",
      "requires": ["reg_await_activation", "reactivate_await_result"],
      "status": "planned",
      "_note": "يمكن الوصول إلى هذه العقدة من مسار التسجيل الجديد أو من مسار إعادة التفعيل أو من حساب نشط قائم"
    },
    {
      "id": "apply_search_job",
      "actor": "باحث عن عمل",
      "action": "البحث في الوظائف المتاحة على منصة كوادر واختيار ما يتوافق مع السيرة الذاتية والمؤهلات",
      "requires": ["apply_check_active"],
      "status": "planned"
    },
    {
      "id": "apply_submit",
      "actor": "باحث عن عمل",
      "action": "تقديم طلب الترشح للوظيفة رقمياً ذاتياً (لا وثائق إضافية مطلوبة — قناة رقمية ذاتية، الوقت المقدر: 11 دقيقة)",
      "requires": ["apply_search_job"],
      "status": "planned"
    },
    {
      "id": "cancel_open_nominations",
      "actor": "باحث عن عمل",
      "action": "فتح قائمة الترشيحات الحالية على منصة كوادر واختيار الترشح المراد إلغاؤه",
      "requires": ["apply_submit"],
      "status": "planned",
      "_branch": "cancellation"
    },
    {
      "id": "cancel_state_reason",
      "actor": "باحث عن عمل",
      "action": "إدخال سبب الإلغاء (مطلوب — الأسباب المحددة غير مُعددة في الوثائق المتاحة)",
      "requires": ["cancel_open_nominations"],
      "status": "planned",
      "_branch": "cancellation"
    },
    {
      "id": "cancel_confirm",
      "actor": "باحث عن عمل",
      "action": "تأكيد إلغاء الترشح رقمياً (قناة رقمية غير مكتملة، الوقت المقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["cancel_state_reason"],
      "status": "planned",
      "_branch": "cancellation"
    },
    {
      "id": "cancel_await_result",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "معالجة طلب الإلغاء وتأكيد سحب الترشح",
      "requires": ["cancel_confirm"],
      "status": "planned",
      "_branch": "cancellation"
    }
  ]
}

```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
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
  },
  "_sources": {
    "registration_min_age": "QA-KAWADER-REACTIVATE#p1:L32-L32",
    "registration_max_age": "QA-KAWADER-REACTIVATE#p1:L32-L32",
    "maximum_nominations": "QA-KAWADER-APPLY#p1:L32-L32",
    "application_documents_listed": "QA-KAWADER-APPLY#p1:L29-L29",
    "cancellation_reason_required": "QA-KAWADER-CANCEL#p1:L31-L31",
    "reactivation_age_range": "QA-KAWADER-REACTIVATE#p1:L32-L32"
  },
  "_change_log": {
    "revision": 2,
    "scope_change": "removed registration; reactivation only",
    "unchanged": ["registration_min_age", "registration_max_age", "maximum_nominations", "application_documents_listed", "cancellation_reason_required", "unknown_inputs"]
  }
}

```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
# حزمة إرشاد منصة كوادر القطرية — إعادة تفعيل حساب معطَّل والترشح لوظيفة

> المصدر: وثائق منصة شارك — ديوان الخدمة المدنية والتطوير الحكومي  
> تاريخ الالتقاط: 2026-11-07  
> نطاق هذه المراجعة: **إعادة تفعيل** (reactivation) — التسجيل لأول مرة خارج النطاق الحالي.  
> ملاحظة: المراجعة البشرية المستقلة للوثائق لا تزال معلقة؛ تحقق من المصدر الرسمي قبل الاعتماد.

---

## أولاً: إعادة تفعيل الحساب المعطَّل

### الهدف
إعادة تفعيل حساب باحث عن عمل على منصة "كوادر" بعد تعطيله بسبب خلل بإحدى الاشتراطات.
[[QA-KAWADER-REACTIVATE#p1:L25-L25]]

### قناة التقديم
رقمية غير مكتملة. [[QA-KAWADER-REACTIVATE#p1:L27-L27]]

### الاشتراطات العامة (مستقلة عن سبب التعطيل)
1. **العمر بين 18 و60 سنة.** [[QA-KAWADER-REACTIVATE#p1:L32-L32]]
2. ألا يكون على مقاعد الدراسة (البكالوريوس). [[QA-KAWADER-REACTIVATE#p1:L33-L33]]
3. أن يكون من الفئات المسموح لها بالتسجيل في "كوادر". [[QA-KAWADER-REACTIVATE#p1:L34-L34]]
4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل مع صاحب الحساب. [[QA-KAWADER-REACTIVATE#p1:L35-L35]]

> ⚠️ **سبب التعطيل غير محدد مسبقاً** — يُحدَّد أثناء المسار، وقد يكون أحد الأسباب التالية:

---

### الفرع أ — سبب التعطيل: الدراسة (الالتحاق بالبكالوريوس)

**الاشتراط الإضافي:** ألا يكون بعد على مقاعد الدراسة. [[QA-KAWADER-REACTIVATE#p1:L33-L33]]

**الوثيقة المطلوبة:**

| # | الوثيقة | الشرط |
|---|---------|-------|
| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **إذا كان سبب التعطيل هو الدراسة** [[QA-KAWADER-REACTIVATE#p1:L29-L29]] |

---

### الفرع ب — سبب التعطيل: نواقص في المرفقات

**الاشتراط الإضافي:** استكمال الملف بالكامل.

**الوثيقة المطلوبة:**

| # | الوثيقة | الشرط |
|---|---------|-------|
| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** [[QA-KAWADER-REACTIVATE#p1:L30-L30]] |

> تفاصيل المرفقات الناقصة المحتملة لم تُعدَّد في الوثيقة المصدر؛ هذا الفرع يُصنَّف ضمن `disabling_reason = null`.

---

### الفرع ج — سبب التعطيل: تعذّر التواصل مع صاحب الحساب

**الاشتراط الإضافي:** التواصل مع الجهة المختصة. [[QA-KAWADER-REACTIVATE#p1:L35-L35]]

**الوثيقة المطلوبة:** لا توجد وثيقة محددة مذكورة في المصدر — يُستنتج أن الإجراء يتم عبر التواصل المباشر.

> الأسباب الكاملة لتعطيل الحساب وتفاصيل فرع التواصل غير مُعددة في الوثيقة المتاحة؛ انظر قسم المجهولات.

---

### مشتركات المسار بعد معالجة سبب التعطيل

| البند | القيمة |
|-------|--------|
| الرسوم | مجانية [[QA-KAWADER-REACTIVATE#p1:L36-L36]] |
| الوقت المقدر | 1 يوم و6 دقائق عمل [[QA-KAWADER-REACTIVATE#p1:L41-L41]] |
| مراجعة الطلب | ديوان الخدمة المدنية والتطوير الحكومي |

---

## ثانياً: الترشح لوظيفة حكومية (مرتبط بنشاط الحساب)

> **شرط الدخول:** الحساب **نشط** بعد إتمام إعادة التفعيل.

### الهدف
الترشح للوظائف المتاحة في منصة كوادر التي تتوافق مع خبرات ومؤهلات الباحث عن عمل.
[[QA-KAWADER-APPLY#p1:L25-L25]]

### قناة التقديم
رقمية ذاتية. [[QA-KAWADER-APPLY#p1:L27-L27]]

### الاشتراطات
1. **حساب نشط** على منصة كوادر (شرط أساسي). [[QA-KAWADER-APPLY#p1:L31-L31]]
2. ألا يتجاوز عدد الترشيحات للباحث الواحد **5 ترشيحات**. [[QA-KAWADER-APPLY#p1:L32-L32]]
3. توافق السيرة الذاتية مع متطلبات الوظيفة. [[QA-KAWADER-APPLY#p1:L33-L33]]

### الوثائق المطلوبة
لا يوجد. [[QA-KAWADER-APPLY#p1:L29-L29]]

### الرسوم
مجانية. [[QA-KAWADER-APPLY#p1:L35-L35]]

### الوقت المقدر
11 دقيقة. [[QA-KAWADER-APPLY#p1:L39-L39]]

---

## ثالثاً: سحب (إلغاء) الترشح

### الهدف
إلغاء ترشح المتعامل إلى أحد الوظائف على منصة "كوادر".
[[QA-KAWADER-CANCEL#p1:L25-L25]]

### قناة التقديم
رقمية غير مكتملة. [[QA-KAWADER-CANCEL#p1:L27-L27]]

### الاشتراطات
أسباب الإلغاء مطلوبة (تُدرج عند التقديم). [[QA-KAWADER-CANCEL#p1:L31-L31]]

> ⚠️ الوثيقة تذكر "أسباب الإلغاء" في خانة الاشتراطات دون تفصيل مسمياتها؛ يُستنتج أن ذكر السبب إلزامي لكن الأسباب المحددة غير مُدرجة في النص المتاح.

### الوثائق المطلوبة
لا يوجد. [[QA-KAWADER-CANCEL#p1:L29-L29]]

### الرسوم
مجانية.

### الوقت المقدر
1 يوم و6 دقائق عمل. [[QA-KAWADER-CANCEL#p1:L37-L37]]

---

## رابعاً: جدول مقارنة المسارات

| البند | إعادة التفعيل (فرع أ: دراسة) | إعادة التفعيل (فرع ب: نواقص) | إعادة التفعيل (فرع ج: تواصل) | الترشح | إلغاء الترشح |
|-------|-------------------------------|-------------------------------|-------------------------------|--------|---------------|
| شرط العمر | 18–60 | 18–60 | 18–60 | لا يُذكر | لا يُذكر |
| حساب مطلوب | معطل (موجود) | معطل (موجود) | معطل (موجود) | نشط | نشط مع ترشح |
| وثيقة خاصة | إفادة بعدم الدراسة | استكمال المرفقات | تواصل مباشر (لا وثيقة محددة) | لا يوجد | لا يوجد |
| الحد الأقصى للترشيحات | — | — | — | 5 | — |
| سبب الإجراء مطلوب | — | — | — | — | نعم |
| الرسوم | مجانية | مجانية | مجانية | مجانية | مجانية |

---

## خامساً: المجهولات (بيانات غير متوفرة في الوثائق)

| المجهول | التفسير |
|---------|---------|
| `individual_eligibility` | تفاصيل "الفئات المسموح لها" بالتسجيل لم تُحدَّد بدقة في المصدر |
| `account_status` | حالة الحساب الفعلية الراهنة (نشط/معطل) والأسباب الكاملة غير متوفرة في الوثائق |
| `current_nominations` | عدد الترشيحات الحالية للباحث غير متوفر |
| `disabling_reason` | الأسباب الكاملة لتعطيل الحساب غير مُعددة — الوثيقة تذكر نماذج جزئية فقط |

---

## المراجع

- [QA-KAWADER-REACTIVATE#p1:L25-L41] — إعادة التفعيل: الهدف والاشتراطات والوثائق والوقت
- [QA-KAWADER-APPLY#p1:L25-L39] — الترشح: الاشتراطات والوثائق والوقت
- [QA-KAWADER-CANCEL#p1:L25-L37] — إلغاء الترشح: الاشتراطات والوثائق والوقت

```

## [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json)

```text
{
  "nodes": [
    {
      "id": "start_disabled_account",
      "actor": "باحث عن عمل",
      "action": "الانطلاق من حساب معطَّل موجود على منصة كوادر — سبب التعطيل غير محدد بعد",
      "requires": [],
      "status": "planned",
      "_note": "نقطة الدخول الوحيدة في هذا النطاق؛ التسجيل لأول مرة خارج النطاق"
    },
    {
      "id": "reactivate_verify_general",
      "actor": "باحث عن عمل",
      "action": "التحقق من استيفاء الاشتراطات العامة لإعادة التفعيل: العمر 18–60، غير دارس (بكالوريوس)، من الفئات المسموح لها",
      "requires": ["start_disabled_account"],
      "status": "planned",
      "_sources": ["QA-KAWADER-REACTIVATE#p1:L32-L34"]
    },
    {
      "id": "reactivate_identify_reason",
      "actor": "باحث عن عمل",
      "action": "تحديد سبب تعطيل الحساب من بين: (أ) الالتحاق بالدراسة — (ب) نواقص في المرفقات — (ج) تعذّر التواصل — (د) سبب آخر غير محدد في المصدر",
      "requires": ["reactivate_verify_general"],
      "status": "planned",
      "_note": "نقطة تفرع إلى ثلاثة فروع متوازية بحسب السبب؛ الأسباب الكاملة غير مُعددة في الوثيقة المصدر",
      "_sources": ["QA-KAWADER-REACTIVATE#p1:L29-L35"]
    },
    {
      "id": "branch_a_prepare_study_doc",
      "actor": "باحث عن عمل",
      "action": "[فرع أ — دراسة] تجهيز إفادة بأنه لم يعد على مقاعد الدراسة",
      "requires": ["reactivate_identify_reason"],
      "status": "planned",
      "_branch": "reason_study",
      "_sources": ["QA-KAWADER-REACTIVATE#p1:L29-L29"]
    },
    {
      "id": "branch_b_complete_attachments",
      "actor": "باحث عن عمل",
      "action": "[فرع ب — نواقص] استكمال المرفقات الناقصة في الملف",
      "requires": ["reactivate_identify_reason"],
      "status": "planned",
      "_branch": "reason_missing_docs",
      "_note": "تفاصيل المرفقات المحددة الناقصة غير مُعددة في المصدر (disabling_reason = null)",
      "_sources": ["QA-KAWADER-REACTIVATE#p1:L30-L30"]
    },
    {
      "id": "branch_c_contact_authority",
      "actor": "باحث عن عمل",
      "action": "[فرع ج — تواصل] التواصل مع الجهة المختصة في ديوان الخدمة المدنية لحل مشكلة تعذّر التواصل",
      "requires": ["reactivate_identify_reason"],
      "status": "planned",
      "_branch": "reason_unreachable",
      "_note": "لا وثيقة محددة مذكورة في المصدر لهذا الفرع — الإجراء يتم عبر التواصل المباشر",
      "_sources": ["QA-KAWADER-REACTIVATE#p1:L35-L35"]
    },
    {
      "id": "reactivate_submit",
      "actor": "باحث عن عمل",
      "action": "تقديم طلب إعادة التفعيل رقمياً عبر منصة كوادر (قناة رقمية غير مكتملة) بعد إتمام الفرع المناسب",
      "requires": [
        "branch_a_prepare_study_doc",
        "branch_b_complete_attachments",
        "branch_c_contact_authority"
      ],
      "status": "planned",
      "_note": "يتطلب إتمام الفرع المنطبق فقط وليس الفروع الثلاثة معاً",
      "_sources": ["QA-KAWADER-REACTIVATE#p1:L27-L27"]
    },
    {
      "id": "reactivate_await_result",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة طلب إعادة التفعيل وإعادة تنشيط الحساب (الوقت المقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["reactivate_submit"],
      "status": "planned",
      "_sources": ["QA-KAWADER-REACTIVATE#p1:L41-L41"]
    },
    {
      "id": "apply_check_active",
      "actor": "باحث عن عمل",
      "action": "التأكد من أن الحساب أصبح نشطاً وأن عدد الترشيحات الحالية أقل من 5",
      "requires": ["reactivate_await_result"],
      "status": "planned",
      "_note": "شرط الحساب النشط مصدره QA-KAWADER-APPLY؛ حد 5 ترشيحات مصدره القاعدة ذاتها",
      "_sources": ["QA-KAWADER-APPLY#p1:L31-L32"]
    },
    {
      "id": "apply_search_job",
      "actor": "باحث عن عمل",
      "action": "البحث في الوظائف المتاحة على منصة كوادر واختيار ما يتوافق مع السيرة الذاتية والمؤهلات",
      "requires": ["apply_check_active"],
      "status": "planned",
      "_sources": ["QA-KAWADER-APPLY#p1:L33-L33"]
    },
    {
      "id": "apply_submit",
      "actor": "باحث عن عمل",
      "action": "تقديم طلب الترشح للوظيفة رقمياً ذاتياً — لا وثائق إضافية مطلوبة (الوقت المقدر: 11 دقيقة)",
      "requires": ["apply_search_job"],
      "status": "planned",
      "_sources": ["QA-KAWADER-APPLY#p1:L29-L29", "QA-KAWADER-APPLY#p1:L39-L39"]
    },
    {
      "id": "cancel_open_nominations",
      "actor": "باحث عن عمل",
      "action": "فتح قائمة الترشيحات الحالية على منصة كوادر واختيار الترشح المراد إلغاؤه",
      "requires": ["apply_submit"],
      "status": "planned",
      "_branch": "cancellation"
    },
    {
      "id": "cancel_state_reason",
      "actor": "باحث عن عمل",
      "action": "إدخال سبب الإلغاء (مطلوب — الأسباب المحددة غير مُعددة في الوثائق المتاحة)",
      "requires": ["cancel_open_nominations"],
      "status": "planned",
      "_branch": "cancellation",
      "_sources": ["QA-KAWADER-CANCEL#p1:L31-L31"]
    },
    {
      "id": "cancel_confirm",
      "actor": "باحث عن عمل",
      "action": "تأكيد إلغاء الترشح رقمياً (قناة رقمية غير مكتملة، الوقت المقدر: 1 يوم و6 دقائق عمل)",
      "requires": ["cancel_state_reason"],
      "status": "planned",
      "_branch": "cancellation",
      "_sources": ["QA-KAWADER-CANCEL#p1:L37-L37"]
    },
    {
      "id": "cancel_await_result",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "معالجة طلب الإلغاء وتأكيد سحب الترشح",
      "requires": ["cancel_confirm"],
      "status": "planned",
      "_branch": "cancellation"
    }
  ]
}

```
