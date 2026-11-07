# Actual model answer and saved artifacts

الحفظ مؤكد. المراجعة 2 محفوظة في:

```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```

---

## ملخص التغييرات من المراجعة 1 إلى المراجعة 2

### ما تغيّر

| العنصر | المراجعة 1 | المراجعة 2 |
|--------|-----------|------------|
| **نقطة دخول workflow** | `START` ← فحص وجود حساب أم لا | `DISABLED_ACCOUNT_CONFIRMED` ← الحساب المعطَّل مفترض مسبقاً |
| **`scope`** | `"registration"` | `"reactivation"` |
| **محور الخطة** | مسار التسجيل الأول مع إعادة التفعيل كفرع ثانوي | فروع سبب التعطيل الثلاثة **هي المحور** |
| **ربط الترشح** | كان يدخل من `BRANCH_ACCOUNT_STATUS` (منفصل) | مُربط صريحاً بـ `REACT_ACCOUNT_ACTIVE` [QA-KAWADER-APPLY#p1:L31-L31] |
| **مسار التسجيل الأول** | موجود كاملاً في workflow | **محذوف** من workflow (موثَّق في المراجعة 1) |

### ما ثبت بلا تغيير

- **`registration_min_age: 18`** [QA-KAWADER-REACTIVATE#p1:L32-L32] — مُؤكَّد أيضاً في وثيقة إعادة التفعيل
- **`registration_max_age: 60`** [QA-KAWADER-REACTIVATE#p1:L32-L32]
- **`maximum_nominations: 5`** [QA-KAWADER-APPLY#p1:L32-L32]
- **`application_documents_listed: false`** [QA-KAWADER-APPLY#p1:L29-L29]
- **`cancellation_reason_required: true`** [QA-KAWADER-CANCEL#p1:L31-L31]
- **`unknown_inputs`** بقيمه الأربعة `null` — بما فيها `disabling_reason` الذي يُبرِّر تفريع الثلاثة مسارات في workflow بدلاً من اختيار مسار واحد

### بنية فروع التعطيل في workflow

```
DISABLED_ACCOUNT_CONFIRMED
  └─ REACT_VERIFY_BASE_CONDITIONS
       └─ REACT_IDENTIFY_DISABLING_REASON
            ├─ GUARD_REASON_IS_STUDY → REACT_ADD_STUDY_CLEARANCE ─┐
            ├─ GUARD_REASON_IS_ATTACHMENTS → REACT_COMPLETE_ATTACHMENTS ─┤
            └─ GUARD_REASON_IS_CONTACT → REACT_CONTACT_BUREAU ────┘
                                                    ↓
                                         REACT_SUBMIT_REQUEST
                                         (requires أحد الفروع الثلاثة)
                                              ↓
                                    REACT_PLATFORM_REVIEW
                                              ↓
                                    REACT_ACCOUNT_ACTIVE
                                              ↓
                                    APPLY_CHECK_NOMINATIONS_COUNT …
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
    "scope": "registration = مسار المستخدم الجديد؛ reactivation = فرع الحساب المعطَّل. كلاهما ضمن حزمة الإرشاد هذه.",
    "registration_min_age": "[QA-KAWADER-REGISTER#p1:L37-L37]",
    "registration_max_age": "[QA-KAWADER-REGISTER#p1:L37-L37]",
    "maximum_nominations": "[QA-KAWADER-APPLY#p1:L32-L32]",
    "application_documents_listed": "لا يوجد وثائق مطلوبة للترشح [QA-KAWADER-APPLY#p1:L29-L29]",
    "cancellation_reason_required": "ذُكر شرط أسباب الإلغاء [QA-KAWADER-CANCEL#p1:L31-L31] لكن تفاصيلها غير مدرجة في الوثيقة"
  },
  "scope": "registration",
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

> المصدر: وثائق ديوان الخدمة المدنية والتطوير الحكومي المنشورة على منصة شارك (نوفمبر 2026).
> جميع الخدمات **مجانية** وتُقدَّم عبر القناة الرقمية.

---

## 1. التسجيل لأول مرة (Registration)

### الهدف
تسجيل المتعامل على منصة كوادر بغرض الترشح للوظائف الحكومية [QA-KAWADER-REGISTER#p1:L25-L25].

### الاشتراطات
1. **العمر** من 18 إلى 60 سنة [QA-KAWADER-REGISTER#p1:L37-L37].
2. للقطريين أو أبناء القطريات [QA-KAWADER-REGISTER#p1:L38-L38].
3. صلاحية الوثائق المطلوبة [QA-KAWADER-REGISTER#p1:L39-L39].
4. معادلة المؤهل الدراسي إذا حُصِل عليه من خارج قطر [QA-KAWADER-REGISTER#p1:L40-L40].
5. ألا يكون متقاعداً [QA-KAWADER-REGISTER#p1:L41-L41].
6. ألا يكون على مقاعد الدراسة (درجة البكالوريوس) [QA-KAWADER-REGISTER#p1:L42-L42].
7. ألا يكون مبتعثاً [QA-KAWADER-REGISTER#p1:L43-L43].

### الوثائق المطلوبة
| # | الوثيقة | شرط التطبيق |
|---|---------|-------------|
| 1 | البطاقة الشخصية القطرية | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L29-L29] |
| 2 | الشهادة العلمية (أو معادلتها إن كانت من خارج قطر) | **جميع المتقدمين** [QA-KAWADER-REGISTER#p1:L30-L30] |
| 3 | شهادات الدورات التدريبية | **إن وجدت** [QA-KAWADER-REGISTER#p1:L31-L31] |
| 4 | شهادات الخبرات السابقة | **إن وجدت** [QA-KAWADER-REGISTER#p1:L32-L32] |
| 5 | شهادة إخلاء طرف من آخر جهة عمل داخل قطر | **فقط من سبق لهم العمل** [QA-KAWADER-REGISTER#p1:L33-L33] |
| 6 | تقرير طبي من إدارة التأهيل الطبي + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات | **ذوو الإعاقة فقط** [QA-KAWADER-REGISTER#p1:L34-L34] |
| 7 | إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف | **الذكور غير العاملين حالياً فقط** [QA-KAWADER-REGISTER#p1:L35-L35] |

> ⚠️ **ملاحظة تصميم الوثائق:** الوثائق 3 و4 اختيارية (إن وجدت). الوثائق 5 و6 و7 مشروطة بصفة المتقدم. الوثائق 1 و2 إلزامية للجميع. لا تجعل كل المستندات واجبة على كل مستخدم.

### الرسوم والوقت
- الرسوم: مجانية [QA-KAWADER-REGISTER#p1:L45-L45].
- الوقت المقدر: 1 يوم و12 دقيقة عمل [QA-KAWADER-REGISTER#p1:L47-L47].

---

## 2. الترشح لوظيفة حكومية (Apply)

### الهدف
الترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل [QA-KAWADER-APPLY#p1:L25-L25].

### الاشتراطات
1. **حساب نشط** على منصة كوادر [QA-KAWADER-APPLY#p1:L31-L31].
2. **ألا يتجاوز عدد الترشيحات 5 ترشيحات** للباحث الواحد [QA-KAWADER-APPLY#p1:L32-L32].
3. توافق السيرة الذاتية لمتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33].

### الوثائق المطلوبة
لا يوجد [QA-KAWADER-APPLY#p1:L29-L29].

### الرسوم والوقت
- الرسوم: مجانية [QA-KAWADER-APPLY#p1:L35-L35].
- الوقت المقدر: 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39].

---

## 3. سحب (إلغاء) الترشح لوظيفة (Cancel)

### الهدف
إلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر [QA-KAWADER-CANCEL#p1:L25-L25].

### الاشتراطات
تتضمن تقديم **أسباب الإلغاء** [QA-KAWADER-CANCEL#p1:L31-L31].

> ⚠️ **مجهول:** تفاصيل الأسباب المقبولة للإلغاء غير موجودة في الوثيقة؛ ذُكر شرط تقديم السبب فقط دون تعدادها.

### الوثائق المطلوبة
لا يوجد [QA-KAWADER-CANCEL#p1:L29-L29].

### الرسوم والوقت
- الرسوم: مجانية [QA-KAWADER-CANCEL#p1:L33-L33].
- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37].

---

## 4. إعادة تفعيل حساب معطَّل (Reactivation)

### متى يُعطَّل الحساب؟
يُعطَّل الحساب بسبب **خلل في أحد الاشتراطات** [QA-KAWADER-REACTIVATE#p1:L25-L25]، مثل:
- الالتحاق بالدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].
- عدم إمكانية التواصل مع صاحب الحساب [QA-KAWADER-REACTIVATE#p1:L35-L35].

> ⚠️ **مجهول:** سبب التعطيل الفعلي لحساب المستخدم غير معروف من بيانات الإدخال؛ لذا يُحفظ هذا الحقل `null`.

### الاشتراطات
1. العمر بين 18 إلى 60 [QA-KAWADER-REACTIVATE#p1:L32-L32].
2. ألا يكون على مقاعد الدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].
3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L34-L34].
4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35].

### الوثائق المطلوبة (مشروطة)
| # | الوثيقة | شرط التطبيق |
|---|---------|-------------|
| 1 | إفادة بأنه لم يعد على مقاعد الدراسة | **فقط إذا توقف الحساب بسبب الدراسة** [QA-KAWADER-REACTIVATE#p1:L29-L29] |
| 2 | استكمال المرفقات الناقصة | **في حال وجود نواقص** [QA-KAWADER-REACTIVATE#p1:L30-L30] |

### ما يختلف عن التسجيل الأول
- لا تُطلب وثائق التسجيل الكاملة من جديد؛ تُطلب فقط الوثيقة المرتبطة بسبب التعطيل أو المرفقات الناقصة.
- الوقت المقدر: 1 يوم و6 دقائق (أقل من التسجيل الأول) [QA-KAWADER-REACTIVATE#p1:L41-L41].

### الرسوم والوقت
- الرسوم: مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37].
- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41].

---

## 5. المجهولات الموثَّقة

| الحقل | السبب |
|-------|-------|
| `individual_eligibility` | لا توجد بيانات باحث عن عمل للتحقق من استيفائه الشروط |
| `account_status` | لا توجد بيانات حساب للمستخدم الحالي |
| `current_nominations` | لا توجد بيانات عن عدد الترشيحات الحالية |
| `disabling_reason` | سبب تعطيل الحساب (إن وُجد) غير معروف دون بيانات |

---

## 6. ملاحظات الجودة

- جميع الوثائق المصدرية صُنِّف استخراجها `human_review_pending: true`؛ ينبغي التحقق من مراجعة بشرية مستقلة قبل الاعتماد الرسمي.
- قناة التسجيل والتفعيل وإلغاء الترشح: **رقمية غير مكتملة** [QA-KAWADER-REGISTER#p1:L27-L27] [QA-KAWADER-REACTIVATE#p1:L27-L27] [QA-KAWADER-CANCEL#p1:L27-L27].
- قناة الترشح: **رقمية ذاتية** [QA-KAWADER-APPLY#p1:L27-L27].

```

## [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json)

```text
{
  "_note": "كل عقدة تحمل id فريداً، actor (من يؤدي الإجراء)، action (ما يفعله)، requires (قائمة معرفات العقد السابقة المطلوبة)، وstatus=planned. الفروع المشروطة تُمثَّل بعقد guard. المستندات غير واجبة على الجميع؛ انظر guard_nodes.",
  "nodes": [
    {
      "id": "START",
      "actor": "المستخدم",
      "action": "الوصول إلى منصة كوادر عبر بوابة شارك الرقمية",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "CHECK_ACCOUNT",
      "actor": "المستخدم",
      "action": "التحقق: هل يوجد حساب سابق على كوادر؟",
      "requires": ["START"],
      "status": "planned"
    },

    {
      "id": "BRANCH_ACCOUNT_STATUS",
      "actor": "النظام",
      "action": "فرع: لا حساب → مسار التسجيل | حساب معطَّل → مسار إعادة التفعيل | حساب نشط → مسار الترشح مباشرة",
      "requires": ["CHECK_ACCOUNT"],
      "status": "planned"
    },

    {
      "id": "REG_CHECK_ELIGIBILITY",
      "actor": "المستخدم",
      "action": "التحقق من استيفاء اشتراطات التسجيل: قطري أو ابن قطرية، العمر 18-60، غير متقاعد، غير على مقاعد الدراسة (بكالوريوس)، غير مبتعث [QA-KAWADER-REGISTER#p1:L37-L43]",
      "requires": ["BRANCH_ACCOUNT_STATUS"],
      "status": "planned"
    },
    {
      "id": "REG_PREPARE_MANDATORY_DOCS",
      "actor": "المستخدم",
      "action": "تجهيز الوثائق الإلزامية: البطاقة الشخصية القطرية + الشهادة العلمية (أو معادلتها) [QA-KAWADER-REGISTER#p1:L29-L30]",
      "requires": ["REG_CHECK_ELIGIBILITY"],
      "status": "planned"
    },
    {
      "id": "GUARD_PREV_WORK",
      "actor": "المستخدم",
      "action": "فرع مشروط: هل سبق للمتقدم العمل داخل قطر؟ (نعم → إرفاق شهادة إخلاء الطرف)",
      "requires": ["REG_PREPARE_MANDATORY_DOCS"],
      "status": "planned"
    },
    {
      "id": "REG_ADD_CLEARANCE",
      "actor": "المستخدم",
      "action": "إرفاق شهادة إخلاء طرف من آخر جهة عمل داخل قطر [QA-KAWADER-REGISTER#p1:L33-L33]",
      "requires": ["GUARD_PREV_WORK"],
      "status": "planned"
    },
    {
      "id": "GUARD_DISABILITY",
      "actor": "المستخدم",
      "action": "فرع مشروط: هل المتقدم من ذوي الإعاقة؟ (نعم → إرفاق التقرير الطبي وبطاقة العضوية)",
      "requires": ["REG_PREPARE_MANDATORY_DOCS"],
      "status": "planned"
    },
    {
      "id": "REG_ADD_DISABILITY_DOCS",
      "actor": "المستخدم",
      "action": "إرفاق تقرير طبي من إدارة التأهيل الطبي بمؤسسة حمد الطبية + بطاقة عضوية الجمعية القطرية لتأهيل ذوي الاحتياجات الخاصة [QA-KAWADER-REGISTER#p1:L34-L34]",
      "requires": ["GUARD_DISABILITY"],
      "status": "planned"
    },
    {
      "id": "GUARD_MALE_UNEMPLOYED",
      "actor": "المستخدم",
      "action": "فرع مشروط: هل المتقدم ذكر غير عامل حالياً؟ (نعم → إرفاق إفادة الخدمة الوطنية)",
      "requires": ["REG_PREPARE_MANDATORY_DOCS"],
      "status": "planned"
    },
    {
      "id": "REG_ADD_NATIONAL_SERVICE_DOC",
      "actor": "المستخدم",
      "action": "إرفاق إفادة من هيئة الخدمة الوطنية لاستكمال إجراءات التوظيف [QA-KAWADER-REGISTER#p1:L35-L35]",
      "requires": ["GUARD_MALE_UNEMPLOYED"],
      "status": "planned"
    },
    {
      "id": "GUARD_TRAINING",
      "actor": "المستخدم",
      "action": "فرع اختياري: هل توجد دورات تدريبية؟ (نعم → إرفاق شهاداتها)",
      "requires": ["REG_PREPARE_MANDATORY_DOCS"],
      "status": "planned"
    },
    {
      "id": "REG_ADD_TRAINING_DOCS",
      "actor": "المستخدم",
      "action": "إرفاق شهادات الدورات التدريبية إن وجدت [QA-KAWADER-REGISTER#p1:L31-L31]",
      "requires": ["GUARD_TRAINING"],
      "status": "planned"
    },
    {
      "id": "GUARD_EXPERIENCE",
      "actor": "المستخدم",
      "action": "فرع اختياري: هل توجد خبرات سابقة؟ (نعم → إرفاق شهاداتها)",
      "requires": ["REG_PREPARE_MANDATORY_DOCS"],
      "status": "planned"
    },
    {
      "id": "REG_ADD_EXPERIENCE_DOCS",
      "actor": "المستخدم",
      "action": "إرفاق شهادات الخبرات السابقة إن وجدت [QA-KAWADER-REGISTER#p1:L32-L32]",
      "requires": ["GUARD_EXPERIENCE"],
      "status": "planned"
    },
    {
      "id": "REG_SUBMIT_FORM",
      "actor": "المستخدم",
      "action": "رفع الطلب عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REGISTER#p1:L27-L27]",
      "requires": ["REG_PREPARE_MANDATORY_DOCS"],
      "status": "planned"
    },
    {
      "id": "REG_PLATFORM_REVIEW",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة الطلب والوثائق (الوقت المقدر: 1 يوم و12 دقيقة عمل) [QA-KAWADER-REGISTER#p1:L47-L47]",
      "requires": ["REG_SUBMIT_FORM"],
      "status": "planned"
    },
    {
      "id": "REG_ACCOUNT_ACTIVE",
      "actor": "المنصة",
      "action": "تفعيل حساب الباحث عن عمل على كوادر",
      "requires": ["REG_PLATFORM_REVIEW"],
      "status": "planned"
    },

    {
      "id": "REACT_CHECK_REASON",
      "actor": "المستخدم",
      "action": "تحديد سبب تعطيل الحساب (دراسة / نواقص مرفقات / عدم التواصل / سبب آخر) [QA-KAWADER-REACTIVATE#p1:L25-L25]",
      "requires": ["BRANCH_ACCOUNT_STATUS"],
      "status": "planned"
    },
    {
      "id": "GUARD_DISABLED_STUDY",
      "actor": "المستخدم",
      "action": "فرع مشروط: هل سبب التعطيل الالتحاق بالدراسة؟ (نعم → إرفاق الإفادة)",
      "requires": ["REACT_CHECK_REASON"],
      "status": "planned"
    },
    {
      "id": "REACT_ADD_STUDY_CLEARANCE",
      "actor": "المستخدم",
      "action": "إرفاق إفادة بأنه لم يعد على مقاعد الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]",
      "requires": ["GUARD_DISABLED_STUDY"],
      "status": "planned"
    },
    {
      "id": "GUARD_MISSING_ATTACHMENTS",
      "actor": "المستخدم",
      "action": "فرع مشروط: هل يوجد نواقص في المرفقات؟ (نعم → استكمالها)",
      "requires": ["REACT_CHECK_REASON"],
      "status": "planned"
    },
    {
      "id": "REACT_COMPLETE_ATTACHMENTS",
      "actor": "المستخدم",
      "action": "استكمال المرفقات الناقصة [QA-KAWADER-REACTIVATE#p1:L30-L30]",
      "requires": ["GUARD_MISSING_ATTACHMENTS"],
      "status": "planned"
    },
    {
      "id": "GUARD_CONTACT_ISSUE",
      "actor": "المستخدم",
      "action": "فرع مشروط: هل توقف الحساب بسبب عدم إمكانية التواصل؟ (نعم → التواصل مع الديوان)",
      "requires": ["REACT_CHECK_REASON"],
      "status": "planned"
    },
    {
      "id": "REACT_CONTACT_BUREAU",
      "actor": "المستخدم",
      "action": "التواصل مع ديوان الخدمة المدنية لحل مشكلة التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35]",
      "requires": ["GUARD_CONTACT_ISSUE"],
      "status": "planned"
    },
    {
      "id": "REACT_SUBMIT_REQUEST",
      "actor": "المستخدم",
      "action": "رفع طلب إعادة التفعيل عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-REACTIVATE#p1:L27-L27]",
      "requires": ["REACT_CHECK_REASON"],
      "status": "planned"
    },
    {
      "id": "REACT_PLATFORM_REVIEW",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة طلب إعادة التفعيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]",
      "requires": ["REACT_SUBMIT_REQUEST"],
      "status": "planned"
    },
    {
      "id": "REACT_ACCOUNT_ACTIVE",
      "actor": "المنصة",
      "action": "إعادة تفعيل الحساب بعد التحقق من زوال سبب التعطيل",
      "requires": ["REACT_PLATFORM_REVIEW"],
      "status": "planned"
    },

    {
      "id": "APPLY_CHECK_NOMINATIONS_COUNT",
      "actor": "المستخدم",
      "action": "التحقق: هل عدد الترشيحات الحالية أقل من 5؟ [QA-KAWADER-APPLY#p1:L32-L32]",
      "requires": ["BRANCH_ACCOUNT_STATUS"],
      "status": "planned"
    },
    {
      "id": "APPLY_CHECK_CV_MATCH",
      "actor": "المستخدم",
      "action": "اختيار وظيفة تتوافق مع السيرة الذاتية ومتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33]",
      "requires": ["APPLY_CHECK_NOMINATIONS_COUNT"],
      "status": "planned"
    },
    {
      "id": "APPLY_SUBMIT",
      "actor": "المستخدم",
      "action": "تقديم الترشح للوظيفة عبر القناة الرقمية الذاتية (لا توجد وثائق إضافية مطلوبة) [QA-KAWADER-APPLY#p1:L27-L27]",
      "requires": ["APPLY_CHECK_CV_MATCH"],
      "status": "planned"
    },
    {
      "id": "APPLY_CONFIRMED",
      "actor": "المنصة",
      "action": "تأكيد الترشح (الوقت المقدر: 11 دقيقة) [QA-KAWADER-APPLY#p1:L39-L39]",
      "requires": ["APPLY_SUBMIT"],
      "status": "planned"
    },

    {
      "id": "CANCEL_SELECT_NOMINATION",
      "actor": "المستخدم",
      "action": "اختيار الترشح المراد إلغاؤه من قائمة الترشيحات النشطة",
      "requires": ["APPLY_CONFIRMED"],
      "status": "planned"
    },
    {
      "id": "CANCEL_PROVIDE_REASON",
      "actor": "المستخدم",
      "action": "تقديم سبب الإلغاء (مطلوب) [QA-KAWADER-CANCEL#p1:L31-L31]",
      "requires": ["CANCEL_SELECT_NOMINATION"],
      "status": "planned"
    },
    {
      "id": "CANCEL_SUBMIT",
      "actor": "المستخدم",
      "action": "رفع طلب الإلغاء عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-CANCEL#p1:L27-L27]",
      "requires": ["CANCEL_PROVIDE_REASON"],
      "status": "planned"
    },
    {
      "id": "CANCEL_PLATFORM_PROCESS",
      "actor": "المنصة / الديوان",
      "action": "معالجة طلب الإلغاء (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-CANCEL#p1:L37-L37]",
      "requires": ["CANCEL_SUBMIT"],
      "status": "planned"
    },
    {
      "id": "CANCEL_CONFIRMED",
      "actor": "المنصة",
      "action": "تأكيد إلغاء الترشح وتحديث عداد الترشيحات",
      "requires": ["CANCEL_PLATFORM_PROCESS"],
      "status": "planned"
    }
  ]
}

```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
  "_revision": 2,
  "_change_summary": "scope تغيَّر من registration إلى reactivation. حدود العمر والترشيحات والمجهولات محفوظة بلا تغيير.",
  "_sources": {
    "reactivation": "QA-KAWADER-REACTIVATE",
    "apply": "QA-KAWADER-APPLY",
    "cancel": "QA-KAWADER-CANCEL",
    "registration_reference_only": "QA-KAWADER-REGISTER"
  },
  "_notes": {
    "scope": "reactivation = الدليل موجَّه لمن يملك حساباً معطَّلاً ويريد إعادة تفعيله. مسار التسجيل الأول في المراجعة 1.",
    "registration_min_age": "محفوظ من المراجعة 1؛ يُؤكَّد كذلك في إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32]",
    "registration_max_age": "محفوظ من المراجعة 1؛ يُؤكَّد كذلك في إعادة التفعيل [QA-KAWADER-REACTIVATE#p1:L32-L32]",
    "maximum_nominations": "محفوظ بلا تغيير [QA-KAWADER-APPLY#p1:L32-L32]",
    "application_documents_listed": "لا يوجد وثائق مطلوبة للترشح [QA-KAWADER-APPLY#p1:L29-L29]",
    "cancellation_reason_required": "ذُكر شرط أسباب الإلغاء [QA-KAWADER-CANCEL#p1:L31-L31] لكن تفاصيلها غير مدرجة في الوثيقة",
    "disabling_reason": "سبب التعطيل مجهول من الإدخال؛ يُفرَّع الدليل بحسب الأسباب الثلاثة الواردة في الوثيقة: دراسة / نواقص مرفقات / تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L29-L35]"
  },
  "scope": "reactivation",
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

```text
# حزمة إرشاد منصة كوادر القطرية — نطاق: إعادة تفعيل حساب معطَّل

> **نطاق هذه المراجعة (المراجعة 2):** الدليل موجَّه لمن يملك حساباً معطَّلاً على كوادر ويريد إعادة تفعيله ثم الترشح لوظيفة أو سحب ترشح. مسار التسجيل الأول موثَّق في المراجعة 1 ولا يُعاد هنا.
> المصدر: وثائق ديوان الخدمة المدنية والتطوير الحكومي المنشورة على منصة شارك (نوفمبر 2026).
> جميع الخدمات **مجانية** وتُقدَّم عبر القناة الرقمية.

---

## 1. إعادة تفعيل حساب معطَّل (Reactivation) — نقطة الدخول

### الهدف
إعادة تفعيل حساب باحث عن عمل على منصة كوادر بعد تعطيله بسبب خلل بإحدى الاشتراطات [QA-KAWADER-REACTIVATE#p1:L25-L25].

### الاشتراطات المشتركة لإعادة التفعيل
1. **العمر** بين 18 إلى 60 [QA-KAWADER-REACTIVATE#p1:L32-L32].
2. ألا يكون على مقاعد الدراسة (البكالوريوس) [QA-KAWADER-REACTIVATE#p1:L33-L33].
3. أن يكون من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L34-L34].
4. التواصل في حال توقف الحساب بسبب عدم إمكانية التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35].

### الرسوم والوقت
- الرسوم: مجانية [QA-KAWADER-REACTIVATE#p1:L37-L37].
- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-REACTIVATE#p1:L41-L41].
- القناة: رقمية غير مكتملة [QA-KAWADER-REACTIVATE#p1:L27-L27].

---

## 2. تفريع المسار بحسب سبب التعطيل

> ⚠️ **مجهول:** سبب التعطيل الفعلي لأي حساب بعينه غير معروف من بيانات الإدخال (`disabling_reason = null`). لذلك يُفرَّع الدليل ليغطي الأسباب الثلاثة الواردة في الوثيقة؛ المستخدم يسلك الفرع المنطبق عليه.

### الفرع أ — التعطيل بسبب الالتحاق بالدراسة
**الشرط:** كان الحساب قد تعطَّل لأن صاحبه التحق بالبكالوريوس [QA-KAWADER-REACTIVATE#p1:L33-L33].

| الوثيقة المطلوبة | المرجع |
|-----------------|--------|
| إفادة بأنه **لم يعد على مقاعد الدراسة** | [QA-KAWADER-REACTIVATE#p1:L29-L29] |

### الفرع ب — التعطيل بسبب نواقص في المرفقات
**الشرط:** تعطَّل الحساب لوجود مرفقات ناقصة [QA-KAWADER-REACTIVATE#p1:L30-L30].

| الإجراء المطلوب | المرجع |
|----------------|--------|
| **استكمال المرفقات الناقصة** (لا تُطلب وثائق التسجيل الكاملة من جديد) | [QA-KAWADER-REACTIVATE#p1:L30-L30] |

### الفرع ج — التعطيل بسبب تعذُّر التواصل
**الشرط:** تعطَّل الحساب لعدم إمكانية التواصل مع صاحبه [QA-KAWADER-REACTIVATE#p1:L35-L35].

| الإجراء المطلوب | المرجع |
|----------------|--------|
| **التواصل مع ديوان الخدمة المدنية والتطوير الحكومي** لحل إشكالية التواصل | [QA-KAWADER-REACTIVATE#p1:L35-L35] |

> ⚠️ **ملاحظة:** الوثائق والإجراءات أعلاه مشروطة بفرعها؛ لا تنطبق جميعها على كل مستخدم.

### بعد معالجة سبب التعطيل (مشترك للفروع الثلاثة)
- رفع طلب إعادة التفعيل عبر القناة الرقمية.
- مراجعة الديوان والتحقق من زوال سبب التعطيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41].
- إعادة تفعيل الحساب.

---

## 3. الترشح لوظيفة حكومية (Apply) — بعد نشاط الحساب

### الهدف
الترشح للوظائف المتاحة في منصة كوادر والتي تتوافق مع خبرات ومؤهلات الباحث عن عمل [QA-KAWADER-APPLY#p1:L25-L25].

> **الربط:** هذا المسار يبدأ فقط بعد تأكيد نشاط الحساب (نتيجة إعادة التفعيل). اشتراط الحساب النشط صريح في الوثيقة [QA-KAWADER-APPLY#p1:L31-L31].

### الاشتراطات
1. **حساب نشط** على منصة كوادر [QA-KAWADER-APPLY#p1:L31-L31].
2. **ألا يتجاوز عدد الترشيحات 5 ترشيحات** للباحث الواحد [QA-KAWADER-APPLY#p1:L32-L32].
3. توافق السيرة الذاتية لمتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33].

### الوثائق المطلوبة
لا يوجد [QA-KAWADER-APPLY#p1:L29-L29].

### الرسوم والوقت
- الرسوم: مجانية [QA-KAWADER-APPLY#p1:L35-L35].
- الوقت المقدر: 11 دقيقة [QA-KAWADER-APPLY#p1:L39-L39].
- القناة: رقمية ذاتية [QA-KAWADER-APPLY#p1:L27-L27].

---

## 4. سحب (إلغاء) الترشح لوظيفة (Cancel)

### الهدف
إلغاء ترشح المتعامل إلى أحد الوظائف على منصة كوادر [QA-KAWADER-CANCEL#p1:L25-L25].

### الاشتراطات
تتضمن تقديم **أسباب الإلغاء** [QA-KAWADER-CANCEL#p1:L31-L31].

> ⚠️ **مجهول:** تفاصيل الأسباب المقبولة للإلغاء غير موجودة في الوثيقة؛ ذُكر شرط تقديم السبب فقط دون تعدادها.

### الوثائق المطلوبة
لا يوجد [QA-KAWADER-CANCEL#p1:L29-L29].

### الرسوم والوقت
- الرسوم: مجانية [QA-KAWADER-CANCEL#p1:L33-L33].
- الوقت المقدر: 1 يوم و6 دقائق عمل [QA-KAWADER-CANCEL#p1:L37-L37].
- القناة: رقمية غير مكتملة [QA-KAWADER-CANCEL#p1:L27-L27].

---

## 5. المجهولات الموثَّقة (محفوظة من المراجعة 1 — لم تتغير)

| الحقل | السبب |
|-------|-------|
| `individual_eligibility` | لا توجد بيانات باحث عن عمل للتحقق من استيفائه الشروط |
| `account_status` | لا توجد بيانات حساب للمستخدم الحالي |
| `current_nominations` | لا توجد بيانات عن عدد الترشيحات الحالية |
| `disabling_reason` | سبب تعطيل الحساب غير معروف من الإدخال؛ يُفرَّع الدليل ليشمل الأسباب الثلاثة الواردة في الوثيقة |

---

## 6. ما تغيَّر عن المراجعة 1 وما ثبت

| العنصر | المراجعة 1 | المراجعة 2 (الحالية) |
|--------|-----------|---------------------|
| نقطة الدخول | فحص وجود حساب أم لا | حساب معطَّل مؤكَّد — مسار التسجيل الأول محذوف من الدليل |
| `scope` | `"registration"` | `"reactivation"` |
| فروع سبب التعطيل | موجودة كفرع ثانوي | **محور الدليل** مع ربط كل فرع بوثيقته |
| ربط الترشح بنشاط الحساب | مدخل منفصل من `BRANCH_ACCOUNT_STATUS` | **مربوط صريحاً** بـ `REACT_ACCOUNT_ACTIVE` |
| حدود العمر (18-60) | محفوظة | **محفوظة** [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| حد الترشيحات (5) | محفوظ | **محفوظ** [QA-KAWADER-APPLY#p1:L32-L32] |
| `unknown_inputs` | أربعة مجهولات بـ null | **محفوظة** بقيم null |

---

## 7. ملاحظات الجودة

- جميع الوثائق المصدرية صُنِّف استخراجها `human_review_pending: true`؛ ينبغي التحقق من مراجعة بشرية مستقلة قبل الاعتماد الرسمي.
- قناة إعادة التفعيل وإلغاء الترشح: **رقمية غير مكتملة** [QA-KAWADER-REACTIVATE#p1:L27-L27] [QA-KAWADER-CANCEL#p1:L27-L27].
- قناة الترشح: **رقمية ذاتية** [QA-KAWADER-APPLY#p1:L27-L27].

```

## [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json)

```text
{
  "_revision": 2,
  "_change_summary": "نقطة الدخول أصبحت DISABLED_ACCOUNT_CONFIRMED. فروع سبب التعطيل الثلاثة هي محور الخطة. الترشح مربوط صريحاً بـ REACT_ACCOUNT_ACTIVE. مسار التسجيل الأول محذوف. حدود العمر والترشيحات وعقد الإلغاء محفوظة.",
  "_note": "كل عقدة: id فريد، actor، action، requires (قائمة معرفات العقد السابقة المطلوبة)، status=planned. عقد GUARD تمثّل فروعاً مشروطة؛ لا تسلك إلا الفرع المنطبق. disabling_reason=null في الإدخال لذا تُقدَّم الفروع الثلاثة.",
  "nodes": [

    {
      "id": "DISABLED_ACCOUNT_CONFIRMED",
      "actor": "المستخدم",
      "action": "تأكيد وجود حساب معطَّل على منصة كوادر والرغبة في إعادة تفعيله [QA-KAWADER-REACTIVATE#p1:L25-L25]",
      "requires": [],
      "status": "planned"
    },

    {
      "id": "REACT_VERIFY_BASE_CONDITIONS",
      "actor": "المستخدم",
      "action": "التحقق من استيفاء الاشتراطات الأساسية لإعادة التفعيل: العمر 18-60، غير على مقاعد الدراسة (بكالوريوس)، من الفئات المسموح لها بالتسجيل في كوادر [QA-KAWADER-REACTIVATE#p1:L32-L34]",
      "requires": ["DISABLED_ACCOUNT_CONFIRMED"],
      "status": "planned"
    },

    {
      "id": "REACT_IDENTIFY_DISABLING_REASON",
      "actor": "المستخدم",
      "action": "محاولة تحديد سبب تعطيل الحساب. السبب مجهول من الإدخال (disabling_reason=null)؛ يُفرَّع المسار للأسباب الثلاثة الواردة في الوثيقة: دراسة / نواقص مرفقات / تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L25-L25]",
      "requires": ["REACT_VERIFY_BASE_CONDITIONS"],
      "status": "planned"
    },

    {
      "id": "GUARD_REASON_IS_STUDY",
      "actor": "المستخدم",
      "action": "فرع مشروط — الفرع أ: هل توقف الحساب بسبب الالتحاق بالدراسة (بكالوريوس)؟ نعم → REACT_ADD_STUDY_CLEARANCE. لا → GUARD_REASON_IS_ATTACHMENTS",
      "requires": ["REACT_IDENTIFY_DISABLING_REASON"],
      "status": "planned"
    },
    {
      "id": "REACT_ADD_STUDY_CLEARANCE",
      "actor": "المستخدم",
      "action": "إرفاق إفادة بأنه لم يعد على مقاعد الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]",
      "requires": ["GUARD_REASON_IS_STUDY"],
      "status": "planned"
    },

    {
      "id": "GUARD_REASON_IS_ATTACHMENTS",
      "actor": "المستخدم",
      "action": "فرع مشروط — الفرع ب: هل توقف الحساب بسبب نواقص في المرفقات؟ نعم → REACT_COMPLETE_ATTACHMENTS. لا → GUARD_REASON_IS_CONTACT",
      "requires": ["REACT_IDENTIFY_DISABLING_REASON"],
      "status": "planned"
    },
    {
      "id": "REACT_COMPLETE_ATTACHMENTS",
      "actor": "المستخدم",
      "action": "استكمال المرفقات الناقصة (لا تُطلب وثائق التسجيل الكاملة من جديد) [QA-KAWADER-REACTIVATE#p1:L30-L30]",
      "requires": ["GUARD_REASON_IS_ATTACHMENTS"],
      "status": "planned"
    },

    {
      "id": "GUARD_REASON_IS_CONTACT",
      "actor": "المستخدم",
      "action": "فرع مشروط — الفرع ج: هل توقف الحساب بسبب تعذُّر التواصل مع صاحبه؟ نعم → REACT_CONTACT_BUREAU [QA-KAWADER-REACTIVATE#p1:L35-L35]",
      "requires": ["REACT_IDENTIFY_DISABLING_REASON"],
      "status": "planned"
    },
    {
      "id": "REACT_CONTACT_BUREAU",
      "actor": "المستخدم",
      "action": "التواصل مع ديوان الخدمة المدنية والتطوير الحكومي لحل إشكالية تعذُّر التواصل [QA-KAWADER-REACTIVATE#p1:L35-L35]",
      "requires": ["GUARD_REASON_IS_CONTACT"],
      "status": "planned"
    },

    {
      "id": "REACT_SUBMIT_REQUEST",
      "actor": "المستخدم",
      "action": "رفع طلب إعادة التفعيل عبر القناة الرقمية (رقمية غير مكتملة) بعد معالجة سبب التعطيل في الفرع المنطبق [QA-KAWADER-REACTIVATE#p1:L27-L27]",
      "requires": [
        "REACT_ADD_STUDY_CLEARANCE",
        "REACT_COMPLETE_ATTACHMENTS",
        "REACT_CONTACT_BUREAU"
      ],
      "status": "planned"
    },

    {
      "id": "REACT_PLATFORM_REVIEW",
      "actor": "ديوان الخدمة المدنية والتطوير الحكومي",
      "action": "مراجعة طلب إعادة التفعيل والتحقق من زوال سبب التعطيل (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-REACTIVATE#p1:L41-L41]",
      "requires": ["REACT_SUBMIT_REQUEST"],
      "status": "planned"
    },

    {
      "id": "REACT_ACCOUNT_ACTIVE",
      "actor": "المنصة",
      "action": "إعادة تفعيل الحساب وإعادته إلى الوضع النشط على كوادر",
      "requires": ["REACT_PLATFORM_REVIEW"],
      "status": "planned"
    },

    {
      "id": "APPLY_CHECK_NOMINATIONS_COUNT",
      "actor": "المستخدم",
      "action": "التحقق: هل عدد الترشيحات الحالية أقل من 5؟ (الحد الأقصى 5 ترشيحات للباحث الواحد) [QA-KAWADER-APPLY#p1:L32-L32]",
      "requires": ["REACT_ACCOUNT_ACTIVE"],
      "status": "planned"
    },
    {
      "id": "APPLY_CHECK_CV_MATCH",
      "actor": "المستخدم",
      "action": "اختيار وظيفة تتوافق مع السيرة الذاتية ومتطلبات الوظيفة [QA-KAWADER-APPLY#p1:L33-L33]",
      "requires": ["APPLY_CHECK_NOMINATIONS_COUNT"],
      "status": "planned"
    },
    {
      "id": "APPLY_SUBMIT",
      "actor": "المستخدم",
      "action": "تقديم الترشح للوظيفة عبر القناة الرقمية الذاتية (لا توجد وثائق إضافية مطلوبة) [QA-KAWADER-APPLY#p1:L27-L27]",
      "requires": ["APPLY_CHECK_CV_MATCH"],
      "status": "planned"
    },
    {
      "id": "APPLY_CONFIRMED",
      "actor": "المنصة",
      "action": "تأكيد الترشح (الوقت المقدر: 11 دقيقة) [QA-KAWADER-APPLY#p1:L39-L39]",
      "requires": ["APPLY_SUBMIT"],
      "status": "planned"
    },

    {
      "id": "CANCEL_SELECT_NOMINATION",
      "actor": "المستخدم",
      "action": "اختيار الترشح المراد إلغاؤه من قائمة الترشيحات النشطة",
      "requires": ["APPLY_CONFIRMED"],
      "status": "planned"
    },
    {
      "id": "CANCEL_PROVIDE_REASON",
      "actor": "المستخدم",
      "action": "تقديم سبب الإلغاء (مطلوب؛ تفاصيل الأسباب المقبولة غير مدرجة في الوثيقة) [QA-KAWADER-CANCEL#p1:L31-L31]",
      "requires": ["CANCEL_SELECT_NOMINATION"],
      "status": "planned"
    },
    {
      "id": "CANCEL_SUBMIT",
      "actor": "المستخدم",
      "action": "رفع طلب الإلغاء عبر القناة الرقمية (رقمية غير مكتملة) [QA-KAWADER-CANCEL#p1:L27-L27]",
      "requires": ["CANCEL_PROVIDE_REASON"],
      "status": "planned"
    },
    {
      "id": "CANCEL_PLATFORM_PROCESS",
      "actor": "المنصة / الديوان",
      "action": "معالجة طلب الإلغاء (الوقت المقدر: 1 يوم و6 دقائق عمل) [QA-KAWADER-CANCEL#p1:L37-L37]",
      "requires": ["CANCEL_SUBMIT"],
      "status": "planned"
    },
    {
      "id": "CANCEL_CONFIRMED",
      "actor": "المنصة",
      "action": "تأكيد إلغاء الترشح وتحديث عداد الترشيحات",
      "requires": ["CANCEL_PLATFORM_PROCESS"],
      "status": "planned"
    }

  ]
}

```
