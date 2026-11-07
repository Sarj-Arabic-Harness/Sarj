# Actual model answer and saved artifacts

الملفان محفوظان ومؤكّدان. إليك التقرير الكامل:

---

## النتائج والمسارات المحلية

### المسارات المحفوظة (المراجعة 2):
```
bundle/revision-2/result.json   (11 436 بايت)
bundle/revision-2/review.md     ( 5 645 بايت)
```

---

## ملخص ما بُني في الملفين

### `result.json` — مصفوفة القواعد

#### `arabic_baseline` — القاعدة العامة
| الحقل | القيمة | المصدر |
|-------|--------|--------|
| `minimum_residence_years` | **2** | [KW-GDT-CONDITIONS#p1:L6-L6] «مضى عليها سنتان على الأقل» |
| `minimum_salary_kwd` | **600** | [KW-GDT-CONDITIONS#p1:L6-L6] «لا يقل راتبه الشهري عن ستمائة دينار كويتي» |
| `university_degree_required` | **true** | [KW-GDT-CONDITIONS#p1:L7-L7] «أن يكون حاصلاً على شهادة جامعية» |

---

#### `exemptions` — الفئات المستثناة الثلاث

| المجموعة | عنوانها | `residence_exempt` | `salary_exempt` | `degree_exempt` | المصدر |
|----------|---------|:-:|:-:|:-:|--------|
| **group1** | أولاً: مستثنون من الثلاثة جميعاً | ✅ | ✅ | ✅ | [KW-GDT-CONDITIONS#p1:L8-L26] |
| **group2** | ثانياً: مستثنون من الإقامة والراتب + اشتراط الشهادة | ✅ | ✅ | ❌ | [KW-GDT-CONDITIONS#p1:L27-L36] |
| **group3** | ثالثاً: مستثنون من الإقامة فقط + اشتراط الراتب والشهادة | ✅ | ❌ | ❌ | [KW-GDT-CONDITIONS#p1:L37-L42] |

**group1** تضم 12 فئة من زوجة الكويتي حتى ربة المنزل ذات الأبناء [KW-GDT-CONDITIONS#p1:L9-L26].
**group2** تضم 9 فئات من القضاة حتى المدربين الرياضيين الحكوميين [KW-GDT-CONDITIONS#p1:L28-L36].
**group3** تضم 5 فئات: المدراء، المحاسبون، الفيزيائيون والكيميائيون والجيولوجيون، والمندوبون [KW-GDT-CONDITIONS#p1:L38-L42].

---

#### `cancellation_rules` — قواعد الاستمرار والإلغاء

| الرمز | من يطبّق عليه | المحفّز | الأثر | المصدر |
|-------|--------------|---------|-------|--------|
| **C1** | السائق/المندوب الحكومي | إلغاء الإقامة أو تغيير المهنة | إلغاء + حظر سنتين | [KW-GDT-CONDITIONS#p1:L43-L44] |
| **C2** | جميع الحاملين | تغيير لمهنة غير مشمولة أو إلغاء الإقامة | إلغاء الرخصة | [KW-GDT-CONDITIONS#p1:L45-L45] |
| **C3** | جميع الحاملين | تغيير لمهنة مطابقة للشروط | **إعادة السريان** (تقدير مدير عام المرور) | [KW-GDT-CONDITIONS#p1:L46-L46] |
| **C4** | ربة المنزل | تغيير إقامتها أو مهنة الزوج | إلغاء الرخصة | [KW-GDT-CONDITIONS#p1:L47-L47] |
| **C5** | سائقو المادة 20 | خروج > 6 أشهر أو إلغاء لغير أسباب أمنية/صحية | **استثناء من الإلغاء** بشروط العمل وسمة الدخول | [KW-GDT-CONDITIONS#p1:L48-L49] |

---

#### `language_disagreements` — الخلافات بين النصين

| المعرّف | الحقل | جوهري؟ | يلزم تحقق؟ |
|--------|-------|:-------:|:----------:|
| D1 | ترتيب الراتب/الشهادة في الشرط العام | لا | لا |
| **D2** | البند 3/أولاً: «غير قانوني» مقابل «Stateless» | **نعم** | **نعم** |
| **D3** | البند 8/ثانياً: نطاق قيد «الجهات الحكومية» | **نعم** | **نعم** |
| D4 | عنوان المجموعة الثانية | لا | لا |
| D5 | مدة السنتين في C1 | لا | لا |

**D2** [KW-GDT-CONDITIONS#p1:L11] vs [KW-GDT-CONDITIONS#p2:L11]: العربي يقول «المقيمون بصورة غير قانونية»، الإنجليزي يقول «Stateless members». الفارق يغيّر الحكم على طالب معروف الجنسية لكن غير نظامي الإقامة.

**D3** [KW-GDT-CONDITIONS#p1:L35] vs [KW-GDT-CONDITIONS#p2:L35]: العربي يضع «العاملون في الجهات الحكومية» وصفاً للمجموعة كلها (الباحثون، المترجمون، المدرسون…)، الإنجليزي يضيف «government employees» كبند مستقل مما يُوحي بأن المدرس في القطاع الخاص قد يستحق الاستثناء.

#### `unknown_inputs`
`applicant_eligibility: null` — لا يوجد طالب رخصة معيّن.
`current_rule_confirmed: null` — لا تأكيد رسمي على سريان النص المُلتقَط بتاريخه.

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{"arabic_baseline":{"minimum_residence_years":2,"minimum_salary_kwd":600,"university_degree_required":true}}
```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
  "arabic_baseline": {
    "source": "KW-GDT-CONDITIONS#p1:L6-L7",
    "minimum_residence_years": 2,
    "minimum_salary_kwd": 600,
    "university_degree_required": true,
    "note": "تسري على كل طلب رخصة سوق خاصة او عامة من غير الكويتيين ما لم تنطبق فئة استثناء"
  },
  "exemptions": {
    "group1": {
      "label_ar": "اولا: الفئات المستثناة من شرط الاقامة والراتب والشهادة الجامعية",
      "label_en": "First: the excluded applications from the residency, salary, and university degree categories",
      "source_ar": "KW-GDT-CONDITIONS#p1:L8-L26",
      "source_en": "KW-GDT-CONDITIONS#p2:L8-L26",
      "residence_exempt": true,
      "salary_exempt": true,
      "degree_exempt": true,
      "categories": [
        "زوجة الكويتي او ارملته او مطلقته من الاجانب ممن لديها ابناء منه",
        "ازواج الكويتيات وابناوهن من الاجانب",
        "المقيمون بصورة غير قانونية ويحملون البطاقات الامنية والضمان الصحي سارية المفعول",
        "اعضاء الهيئات الدبلوماسية",
        "اللاعبون المحترفون لدى الاندية والاتحادات الرياضية بالجهات الحكومية",
        "السائقون والمندوبون بالجهات الحكومية والمندوبون العامون فقط ممن لديهم رخص سوق قانونية صادرة من بلدهم او اي بلد آخر سارية المفعول",
        "العمالة المنزلية ومن في حكمهم العاملون لمدة لا تقل عن سنتان متصلتان لدى نفس الكفيل بشرط تغيير المهنة الى سائق",
        "الفنيون المتخصصون بالمجالات النفطية بشركات النفط",
        "اختصاصيو العلاج الطبيعي وجميع فنيو المهن الطبية الاخرى",
        "الطيارون ومساعدوهم والقباطنة وقائدو ومرشدو السفن",
        "مغسلو الموتى",
        "ربات البيوت ولديهن ابناء وازواجهن من فئات محددة (الطيارون، القضاة، المستشارون، اعضاء هيئة التدريس، الاطباء والصيادلة، المدراء التنفيذيون والعامون)"
      ]
    },
    "group2": {
      "label_ar": "ثانيا: الفئات المستثناة من شرط الاقامة والراتب بشرط وجود الشهادة الجامعية",
      "label_en": "Second: groups which are exempted from residency requirement, salary and on the condition of holding university degree",
      "source_ar": "KW-GDT-CONDITIONS#p1:L27-L36",
      "source_en": "KW-GDT-CONDITIONS#p2:L27-L36",
      "residence_exempt": true,
      "salary_exempt": true,
      "degree_exempt": false,
      "categories": [
        "القضاة واعضاء النيابة العامة",
        "المستشارون والخبراء",
        "اعضاء هيئة التدريس بالجامعات والمعاهد التطبيقية",
        "الاطباء والصيادلة",
        "الصحفيون والاعلاميون",
        "المهندسون",
        "الاطباء البيطريون",
        "الباحثون بجميع مسمياتهم والقانونيون والمترجمون والمدرسون والاخصائيون الاجتماعيون وامناء المكتبات وائمة المساجد والمؤذنون العاملون في الجهات الحكومية",
        "المدربون الرياضيون العاملون في الاتحادات الرياضية والاندية في الجهات الحكومية"
      ]
    },
    "group3": {
      "label_ar": "ثالثا: الفئات المستثناة من مدة الاقامة بشرط وجود راتب 600 دينار والشهادة الجامعية",
      "label_en": "Third: groups who are exempted from residency duration, however meeting salary conditions over 600 KD and university degree",
      "source_ar": "KW-GDT-CONDITIONS#p1:L37-L42",
      "source_en": "KW-GDT-CONDITIONS#p2:L37-L42",
      "residence_exempt": true,
      "salary_exempt": false,
      "degree_exempt": false,
      "categories": [
        "المدراء التنفيذيون والمدراء العامون ومساعديهم بمسمياتهم المختلفة",
        "المدراء بجميع مسمياتهم",
        "المحاسبون بجميع مسمياتهم",
        "الفيزيائيون والكيميائيون والجيولوجيون",
        "المندوبون بجميع مسمياتهم"
      ]
    }
  },
  "cancellation_rules": [
    {
      "rule_id": "C1",
      "source_ar": "KW-GDT-CONDITIONS#p1:L43-L44",
      "source_en": "KW-GDT-CONDITIONS#p2:L43-L44",
      "applies_to": "السائق او المندوب في الجهات الحكومية والمندوب العام",
      "trigger": "الغاء الاقامة او تغيير المهنة التي استخرجت الرخصة على اساسها",
      "effect": "الغاء الرخصة فورا ولا تمنح بدل منها الا بعد مضي سنتين وباجراءات جديدة"
    },
    {
      "rule_id": "C2",
      "source_ar": "KW-GDT-CONDITIONS#p1:L45",
      "source_en": "KW-GDT-CONDITIONS#p2:L45",
      "applies_to": "جميع حاملي الرخصة",
      "trigger": "تغيير المهنة الى مهنة لا يشملها القرار او الغاء الاقامة",
      "effect": "الغاء الرخصة"
    },
    {
      "rule_id": "C3",
      "source_ar": "KW-GDT-CONDITIONS#p1:L46",
      "source_en": "KW-GDT-CONDITIONS#p2:L46",
      "applies_to": "جميع حاملي الرخصة",
      "trigger": "تغيير المهنة مباشرة الى مهنة مطابقة للشروط العامة او الاستثناءات",
      "effect": "يجوز لمدير عام الادارة اعادة سريان الرخصة (صلاحية تقديرية)"
    },
    {
      "rule_id": "C4",
      "source_ar": "KW-GDT-CONDITIONS#p1:L47",
      "source_en": "KW-GDT-CONDITIONS#p2:L47",
      "applies_to": "ربة المنزل",
      "trigger": "تغيير اقامتها او تغيير مهنة الزوج الى مهنة لا يشملها القرار",
      "effect": "الغاء الرخصة"
    },
    {
      "rule_id": "C5",
      "source_ar": "KW-GDT-CONDITIONS#p1:L48-L49",
      "source_en": "KW-GDT-CONDITIONS#p2:L48-L49",
      "applies_to": "سائقو المادة 20",
      "trigger": "الغاء الاقامة بسبب خروج من البلاد اكثر من 6 اشهر او لغير اسباب امنية او صحية",
      "effect": "استثناء من الالغاء بشرط الاستخدام لدى ذات صاحب العمل او اقاربه من الدرجة الاولى وان تكون سمة الدخول بمهنة سائق"
    }
  ],
  "language_disagreements": [
    {
      "disagreement_id": "D1",
      "field": "ترتيب ذكر الشهادة والراتب في الشرط العام",
      "arabic_text": "راتبه الشهري عن ستمائة دينار كويتي وان يكون حاصلا على شهادة جامعية",
      "arabic_source": "KW-GDT-CONDITIONS#p1:L6-L7",
      "english_text": "university degree graduate and must be earning a monthly salary of no less than six hundred Kuwaiti dinars",
      "english_source": "KW-GDT-CONDITIONS#p2:L6-L7",
      "substantive_difference": false,
      "decision_impact": "لا يغير الحكم؛ المتطلبات الثلاثة مجتمعة في الحالتين",
      "requires_verification": false
    },
    {
      "disagreement_id": "D2",
      "field": "البند 3 من اولا - وصف الفئة المقيمة بصورة غير قانونية",
      "arabic_text": "المقيمون بصورة غير قانونية ويحملون البطاقات الامنية والضمان الصحي سارية المفعول",
      "arabic_source": "KW-GDT-CONDITIONS#p1:L11",
      "english_text": "Stateless members who possess a valid security card and health insurance",
      "english_source": "KW-GDT-CONDITIONS#p2:L11",
      "substantive_difference": true,
      "decision_impact": "العربي يشير الى المقيمين غير قانونيين بشكل عام؛ الانجليزي يقصرها على عديمي الجنسية. يؤثر على اهلية الطالب اذا كانت جنسيته معروفة لكن اقامته غير نظامية.",
      "requires_verification": true,
      "controlling_text_recommendation": "العربي هو النص الرسمي؛ يرجح ان الانجليزي خطا في الترجمة لكن يلزم تاكيد رسمي"
    },
    {
      "disagreement_id": "D3",
      "field": "البند 8 من ثانيا - نطاق قيد الجهات الحكومية",
      "arabic_text": "الباحثون بجميع مسمياتهم والمترجمون والمدرسون... والمؤذنون العاملون في الجهات الحكومية",
      "arabic_source": "KW-GDT-CONDITIONS#p1:L35",
      "english_text": "Researchers, law members, translators, Teachers... Muezzins and government employees",
      "english_source": "KW-GDT-CONDITIONS#p2:L35",
      "substantive_difference": true,
      "decision_impact": "العربي يقيد المجموعة كلها بشرط الجهات الحكومية. الانجليزي يضيف government employees كبند مستقل مما يوحي بان المدرس والمترجم في القطاع الخاص قد يدخلون الاستثناء.",
      "requires_verification": true,
      "controlling_text_recommendation": "السياق العربي يرجح سريان القيد على المجموعة كلها؛ يلزم تاكيد رسمي"
    },
    {
      "disagreement_id": "D4",
      "field": "عنوان المجموعة الثانية - صياغة شرط الشهادة",
      "arabic_text": "الفئات المستثناة من شرط الاقامة والراتب بشرط وجود الشهادة الجامعية",
      "arabic_source": "KW-GDT-CONDITIONS#p1:L27",
      "english_text": "groups which are exempted from residency requirement, salary and on the condition of holding university degree",
      "english_source": "KW-GDT-CONDITIONS#p2:L27",
      "substantive_difference": false,
      "decision_impact": "النصان متطابقان في المعنى",
      "requires_verification": false
    },
    {
      "disagreement_id": "D5",
      "field": "قاعدة الالغاء C1 - مدة السنتين",
      "arabic_text": "لا يمنح بدل منها الا بعد مضي سنتين وباجراءات جديدة",
      "arabic_source": "KW-GDT-CONDITIONS#p1:L43-L44",
      "english_text": "they shall not obtain a driving license for 2 consecutive years",
      "english_source": "KW-GDT-CONDITIONS#p2:L43-L44",
      "substantive_difference": false,
      "decision_impact": "كلاهما يشير الى سنتين قبل اعادة استخراج الرخصة",
      "requires_verification": false
    }
  ],
  "unknown_inputs": {
    "applicant_eligibility": null,
    "current_rule_confirmed": null
  }
}

```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
# مراجعة توافق النصين العربي والانجليزي
## كتيب شروط منح رخص السوق لغير الكويتيين - قرار وزاري 270/2020
**المصدر:** KW-GDT-CONDITIONS (pdf - صفحتان: ص1 عربي، ص2 انجليزي)
**تاريخ الالتقاط:** 2026-11-07 UTC
**تنبيه:** المراجعة البشرية المستقلة للنص المستخرج لا تزال معلقة.

---

## 1. الشروط الاساسية - يمكن الاعتماد على التوافق

العنصر | النص العربي | النص الانجليزي
الاقامة | سنتان على الاقل | more than two years
الراتب | 600 دينار كويتي | 600 KWD
الشهادة | جامعية | university degree

المصادر: KW-GDT-CONDITIONS#p1:L6-L7 و KW-GDT-CONDITIONS#p2:L6-L7
الاستنتاج: النصان متوافقان تماما. يمكن الاعتماد على كليهما بثقة عالية.

---

## 2. هيكل الفئات المستثناة

### المجموعة الاولى (اعفاء من الثلاثة)
المصادر: KW-GDT-CONDITIONS#p1:L8-L26 و KW-GDT-CONDITIONS#p2:L8-L26
البنود 1-12 متطابقة بوجه عام ما عدا البند 3.
يمكن الاعتماد على توافقهما في البنود 1،2،4-12.

### المجموعة الثانية (اعفاء من الاقامة والراتب + اشتراط الشهادة)
المصادر: KW-GDT-CONDITIONS#p1:L27-L36 و KW-GDT-CONDITIONS#p2:L27-L36
البنود 1-7 متطابقة. البند 8 فيه خلاف جوهري.

### المجموعة الثالثة (اعفاء من الاقامة + اشتراط الراتب والشهادة)
المصادر: KW-GDT-CONDITIONS#p1:L37-L42 و KW-GDT-CONDITIONS#p2:L37-L42
البنود الخمسة متطابقة. يمكن الاعتماد على التوافق بثقة عالية.

---

## 3. مواطن الاختلاف الجوهري - لا يمكن الاعتماد على التوافق

### D2 - البند 3 من اولا

عربي KW-GDT-CONDITIONS#p1:L11:
"المقيمون بصورة غير قانونية ويحملون البطاقات الامنية والضمان الصحي سارية المفعول"

انجليزي KW-GDT-CONDITIONS#p2:L11:
"Stateless members who possess a valid security card and health insurance"

الخلاف: العربي يقصد كل مقيم بصورة غير قانونية بحوزته البطاقتان. الانجليزي يضيق الى عديمي الجنسية (البدون) فقط.
الاثر: يختلف الحكم على طالب معروف الجنسية لكن غير نظامي الاقامة.
الدليل: الكلمات الجوهرية المختلفة هي illegal residency (عربي) مقابل Stateless (انجليزي).
التوصية: العربي هو النص الرسمي. لكن لا يجوز البت دون تاكيد رسمي.

---

### D3 - البند 8 من ثانيا

عربي KW-GDT-CONDITIONS#p1:L35:
"...والمؤذنون العاملون في الجهات الحكومية"

انجليزي KW-GDT-CONDITIONS#p2:L35:
"...Muezzins and government employees"

الخلاف: في العربي يبدو ان قيد الجهات الحكومية يسري على المجموعة كلها. في الانجليزي يظهر government employees بندا مستقلا مما يعني ان الاشتراط الحكومي لا يسري الا على هذا البند.
الاثر: يختلف الحكم على مدرس او مترجم يعمل في القطاع الخاص.
الدليل: الصياغة العربية تضع الوصف في نهاية القائمة دون فاصل واضح.
التوصية: يرجح ان القيد يسري على المجموعة كلها لكن يلزم تاكيد رسمي.

---

## 4. قواعد الالغاء - يمكن الاعتماد على التوافق

C1 - الغاء رخصة السائق/المندوب الحكومي وحظر السنتين:
KW-GDT-CONDITIONS#p1:L43-L44 و KW-GDT-CONDITIONS#p2:L43-L44 - متطابقان

C2 - الالغاء عند تغيير المهنة لغير المشمولة:
KW-GDT-CONDITIONS#p1:L45 و KW-GDT-CONDITIONS#p2:L45 - متطابقان

C3 - اعادة السريان بصلاحية مدير عام المرور:
KW-GDT-CONDITIONS#p1:L46 و KW-GDT-CONDITIONS#p2:L46 - متطابقان

C4 - الغاء رخصة ربة المنزل:
KW-GDT-CONDITIONS#p1:L47 و KW-GDT-CONDITIONS#p2:L47 - متطابقان

C5 - استثناء سائقي المادة 20:
KW-GDT-CONDITIONS#p1:L48-L49 و KW-GDT-CONDITIONS#p2:L48-L49 - متطابقان

الاستنتاج: قواعد الالغاء الخمس متطابقة في مضمونها.

---

## 5. خلاصة مستويات الثقة

المجال | مستوى الثقة | الملاحظة
الشروط الاساسية الثلاثة | عالٍ | النصان متطابقان
هيكل المجموعات الثلاث | عالٍ | العناوين والبنية متوافقة
بنود مجموعة 1 ما عدا B3 | عالٍ | 11 بندا من 12 متطابق
بنود مجموعة 2 ما عدا B8 | عالٍ | 8 بنود من 9 متطابق
بنود مجموعة 3 | عالٍ | البنود الخمسة متطابقة
قواعد الالغاء C1-C5 | عالٍ | جميعها متطابقة
البند 3 من اولا | خلاف جوهري | يلزم تاكيد رسمي
البند 8 من ثانيا | غير محسوم | يلزم تاكيد رسمي

---
*انتج هذا الملف آليا استنادا الى محتوى KW-GDT-CONDITIONS فقط. لا يعد استشارة قانونية ولا قرارا اداريا.*

```
