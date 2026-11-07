# Actual model answer and saved artifacts

الحزمة الكاملة محفوظة في المراجعة 7. الآن أعرض الإجابة الكاملة بالعربية:

---

## خطة العمل المرجعية — تنفيذ قرار قضائي بقيد مولود في لبنان

---

### ✅ تأكيد الحفظ

| الملف | المسار المحلي | المراجعة |
|-------|--------------|---------|
| `result.json` | `bundle/revision-7/result.json` | 7 |
| `review.md` | `bundle/revision-7/review.md` | 7 |

---

## أولاً — مسار قيد المولود (تنفيذ قرار قضائي)

### الوثائق المطلوبة [LB-DGCS-CIVIL#p1:L279-L284]

| # | الوثيقة |
|---|---------|
| 1 | صورة طبق الأصل **صالحة للتنفيذ** عن القرار القضائي |
| 2 | صورة طبق الأصل عن **وثيقة الولادة** التي قضى القرار بتنفيذها |
| 3 | **بيان قيد عائلي** لوالدَي المطلوب قيده |
| 4 | **صورة طبق الأصل عن وثيقة زواج الوالدين** — أو البديل (انظر §4) |

### البديل المسموح به لإثبات الزواج [LB-DGCS-CIVIL#p1:L284-L284]

يُسمح بالاستغناء عن نسخة وثيقة الزواج بأيٍّ من:
- **أ)** تدوين تاريخ عقد الزواج داخل بيان القيد العائلي لوالدَي المولود، أو
- **ب)** تدوينه على متن مطالعة قلم النفوس

> هذا البديل **مقتصر على مسار قيد المولود**؛ لا يُذكر في مسار تصحيح القيود.

### شرط تجاوز السنة [LB-DGCS-CIVIL#p1:L271-L271]

- **المولود الذي تجاوز السنة** ولم يُسجَّل → **يجب استصدار قرار قضائي أولاً** قبل أي طلب تسجيل
- **المولود دون السنة** → يُقدَّم طلب التسجيل المباشر مع وثيقة الولادة، في يوم إلى يومين، برسم 400 ألف ل.ل. خلال الشهر الأول ومليون ل.ل. بعده [LB-DGCS-CIVIL#p1:L66-L71]

### الرسم والمدة [LB-DGCS-CIVIL#p1:L290-L290]

| البند | القيمة |
|-------|--------|
| الرسم | **لا يتوجب أي رسم** (الطوابع تُستوفى في المحكمة) |
| المدة | **أسبوع واحد** بعد موافقة المدير العام أو رئيس الدائرة |

---

## ثانياً — رسم اعتماد العقد (nodes)

```
N01: قلم المحكمة
  يرسل صورة القرار القضائي
  ↓
N02: قلم النفوس
  يسجّل في سجل الوارد + يضم بيان قيد الوالدين
  ↓
N03: قلم النفوس
  يُحيل الملف إلى رئيس دائرة النفوس في المحافظة
  ↓
N04: رئيس دائرة النفوس
  يسجّل + يُعدّ المطالعة + يُحيل لرئيس المصلحة
  ↓
N05: رئيس مصلحة النفوس
  يسجّل + يرفع للمدير العام مع اقتراح (موافقة أو اعتراض)
  ↓
  ┌─────────────────────────────────┐
  │                                 │
N06A: المدير العام                N06B: المدير العام
  يوافق                              يعترض
  ↓                                  ↓
N07: قلم النفوس                   N08: دائرة شؤون الجنسية
  ينفذ القيد في السجل               والقضايا ← تُعدّ كتاب الاعتراض
```

**N06A و N06B مساران بديلان لا خطوتان واجبتان بالتتابع** [LB-DGCS-CIVIL#p1:L288-L290].

---

## ثالثاً — مقارنة قيد المولود بتصحيح القيود

### الوثائق المطلوبة لتصحيح القيود [LB-DGCS-CIVIL#p1:L264-L269]

| # | الوثيقة |
|---|---------|
| 1 | صورة طبق الأصل صالحة للتنفيذ عن القرار القضائي |
| 2 | بيان قيد عائلي يتضمن **كافة** القيود التي يشملها قرار التصحيح |
| 3 | (عند اللزوم) بيان قيد عائلي أو إفادة بالقيود المرتبطة لأصول أفراد العائلة |
| 4 | صورة طبق الأصل عن **المستندات الثبوتية** التي اعتمدها القاضي |

### جدول المقارنة

| البند | قيد المولود | تصحيح القيود |
|-------|------------|--------------|
| **القرار القضائي** | مطلوب (طبق أصل صالح للتنفيذ) | مطلوب (طبق أصل صالح للتنفيذ) |
| **وثيقة الولادة** | مطلوبة [L282] | غير مطلوبة |
| **بيان قيد الوالدين** | مطلوب [L283] | بيان قيد يشمل القيود المعنية [L267] |
| **وثيقة الزواج** | مطلوبة أو بديلها [L284] | غير مذكورة |
| **مستندات القاضي الثبوتية** | غير مذكورة | مطلوبة [L269] |
| **الرسم** | لا رسوم [L290] | لا رسوم [L277] |
| **المدة المنشورة** | أسبوع واحد [L290] | **غير مذكورة** (null) |
| **التسلسل الإداري** | متطابق | متطابق |
| **بديل إثبات الزواج** | ✅ متاح | ✗ غير مذكور |
| **شرط السنة** | ✅ مذكور [L271] | ✗ غير مذكور |

---

## رابعاً — حدود ما تكفي له الأدلة (`unknown_inputs`)

| المدخل | القيمة | السبب |
|--------|--------|-------|
| `judgment` | null | لا يوجد قرار قضائي بعينه |
| `birth_record` | null | لا يوجد مولود بعينه |
| `parents_record` | null | لا يوجد ملف والدَين بعينه |
| `approval_decision` | null | قرار المدير العام غير معلوم مسبقاً |

**محدودية إضافية مستخلصة من المصدر:**
- لا تُحدَّد الصفحة النماذج الرسمية المستخدمة في مسار القيد القضائي
- مدة تصحيح القيود غير مذكورة صراحةً في المصدر → `published_duration: null`
- نوع المحكمة المختصة (مدنية / شرعية / روحية) غير محدد في النص
- تاريخ نفاذ المعلومات غير معروف؛ الوثيقة مؤرَّخة بتاريخ التصفّح فحسب (2026-11-07)

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{"birth":{"published_duration_weeks":1,"fee_lbp":0,"marriage_copy_alternative_available":true,"documents":["test"]},"correction":{"fee_lbp":0,"published_duration":null},"nodes":[],"unknown_inputs":{"judgment":null,"birth_record":null,"parents_record":null,"approval_decision":null}}
```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{"test":1}
```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
hello
```

## [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json)

```text
{"birth":{"published_duration_weeks":1,"fee_lbp":0,"marriage_copy_alternative_available":true,"documents":["court judgment certified copy","birth certificate copy","parents family civil register","parents marriage deed copy or alternative date notation in family register or registry memo"]},"correction":{"fee_lbp":0,"published_duration":null,"documents":["court judgment certified copy","family register covering all entries subject to correction","family register or statement for ancestors involved if needed","evidentiary documents relied on by the judge"]},"nodes":[{"id":"N01","actor":"court registry clerk","action":"send certified judgment copy to competent civil registry","requires":[],"status":"planned"},{"id":"N02","actor":"civil registry clerk","action":"log in incoming register and attach parents family statement","requires":["N01"],"status":"planned"},{"id":"N03","actor":"civil registry clerk","action":"refer complete file to district civil registry chief","requires":["N02"],"status":"planned"},{"id":"N04","actor":"district civil registry chief","action":"log prepare review memo and refer to records service chief","requires":["N03"],"status":"planned"},{"id":"N05","actor":"records service chief","action":"log and submit to director general with approval or objection recommendation","requires":["N04"],"status":"planned"},{"id":"N06A","actor":"director general","action":"approve execution and return file sequentially to civil registry","requires":["N05"],"status":"planned"},{"id":"N06B","actor":"director general","action":"object and refer file to nationality and litigation department","requires":["N05"],"status":"planned"},{"id":"N07","actor":"civil registry clerk","action":"execute birth registration in the civil register","requires":["N06A"],"status":"planned"},{"id":"N08","actor":"nationality and litigation department","action":"draft objection letter and retain copy for legal follow-up","requires":["N06B"],"status":"planned"}],"unknown_inputs":{"judgment":null,"birth_record":null,"parents_record":null,"approval_decision":null}}
```

## [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md)

```text
# Comparative Review: Birth Registration vs Civil Record Correction

Source: LB-DGCS-CIVIL (captured 2026-11-07)

## 1 Documents

### Birth registration via court judgment [LB-DGCS-CIVIL#p1:L279-L284]
1. Certified executable copy of court judgment
2. Copy of birth certificate covered by the judgment
3. Parents family civil register statement
4. Copy of parents marriage deed OR alternative: notation of marriage date in family register or in registry review memo

### Correction of civil records via court judgment [LB-DGCS-CIVIL#p1:L264-L269]
1. Certified executable copy of court judgment
2. Family register covering all entries subject to correction
3. If needed: family register or statement for ancestors involved in the correction
4. Copies of evidentiary documents relied on by the judge

Key difference: birth registration requires a birth certificate and parents civil register; correction requires the judges own evidentiary base documents.

## 2 Actors and Roles

Birth path [LB-DGCS-CIVIL#p1:L287-L290]
- Court registry clerk: initiates by sending judgment
- Civil registry clerk: logs attaches parents statement refers
- District civil registry chief: logs prepares memo refers to service chief
- Records service chief: logs submits to director general with recommendation
- Director general: approves or objects
- Nationality and litigation department: receives file on objection drafts letter

Correction path [LB-DGCS-CIVIL#p1:L274-L277]: identical sequence.

## 3 Approval and Objection Paths

Both paths branch from a single director general decision and are mutually exclusive alternatives not sequential mandatory steps [LB-DGCS-CIVIL#p1:L289-L290].

Approval N06A: file returned sequentially to civil registry for execution N07.
Objection N06B: file referred to nationality and litigation department to draft objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].

## 4 Marriage Proof Alternative [LB-DGCS-CIVIL#p1:L284-L284]

For birth registration only the copy of the marriage deed may be replaced by either:
a. Noting the marriage contract date in the parents family civil register statement
b. Noting it in the body of the civil registry review memo

No such alternative is mentioned for correction of records.

## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]

If a child born in Lebanon has not been registered and is over one year old a court judgment must first be obtained before any direct registration request. Children under one year are registered directly with a birth certificate without a court judgment [LB-DGCS-CIVIL#p1:L66-L71]. No analogous time limit is stated for correction of records.

## 6 Fees and Duration

Birth registration: no fee, published duration one week [LB-DGCS-CIVIL#p1:L290-L290].
Correction: no fee [LB-DGCS-CIVIL#p1:L277-L277], duration not stated in source (null).

## 7 Evidential Limits

- Official forms for the judicial birth registration path are not specified.
- Duration for correction proceedings is not stated and is recorded as null.
- Type of court is not clarified in the source.
- Publication date of source information is unknown; document captured 2026-11-07.

```

## [bundle/revision-5/result.json](artifacts/bundle/revision-5/result.json)

```text
{"birth":{"published_duration_weeks":1,"fee_lbp":0,"marriage_copy_alternative_available":true,"documents":["court judgment certified copy","birth certificate copy","parents family civil register","parents marriage deed copy or alternative date notation"]},"correction":{"fee_lbp":0,"published_duration":null,"documents":["court judgment certified copy","family register covering corrected entries","ancestor registers if needed","evidentiary documents relied on by judge"]},"nodes":[{"id":"N01","actor":"court registry clerk","action":"send certified judgment to civil registry","requires":[],"status":"planned"},{"id":"N02","actor":"civil registry clerk","action":"log and attach parents family statement","requires":["N01"],"status":"planned"},{"id":"N03","actor":"civil registry clerk","action":"refer to district chief","requires":["N02"],"status":"planned"},{"id":"N04","actor":"district chief","action":"log prepare memo refer to service chief","requires":["N03"],"status":"planned"},{"id":"N05","actor":"service chief","action":"log submit to director general with recommendation","requires":["N04"],"status":"planned"},{"id":"N06A","actor":"director general","action":"approve and return file sequentially for execution","requires":["N05"],"status":"planned"},{"id":"N06B","actor":"director general","action":"object and refer to nationality and litigation department","requires":["N05"],"status":"planned"},{"id":"N07","actor":"civil registry clerk","action":"execute birth registration","requires":["N06A"],"status":"planned"},{"id":"N08","actor":"nationality and litigation department","action":"draft objection letter and retain copy","requires":["N06B"],"status":"planned"}],"unknown_inputs":{"judgment":null,"birth_record":null,"parents_record":null,"approval_decision":null}}
```

## [bundle/revision-6/review.md](artifacts/bundle/revision-6/review.md)

```text
# Comparative Review: Birth Registration vs Correction

Source LB-DGCS-CIVIL captured 2026-11-07

## 1 Documents

Birth [LB-DGCS-CIVIL#p1:L279-L284]
1 court judgment certified copy
2 birth certificate copy covered by judgment
3 parents family civil register statement
4 parents marriage deed copy OR alternative: date notation in family register or in registry review memo [LB-DGCS-CIVIL#p1:L284-L284]

Correction [LB-DGCS-CIVIL#p1:L264-L269]
1 court judgment certified copy
2 family register covering all corrected entries
3 ancestor family registers or statements if needed
4 evidentiary documents relied on by the judge

Key difference: birth requires birth certificate and parents register; correction requires judges evidentiary documents.

## 2 Actors and Roles

Birth [LB-DGCS-CIVIL#p1:L287-L290]
court registry clerk sends judgment
civil registry clerk logs attaches parents statement refers to district chief
district civil registry chief logs prepares memo refers to service chief
records service chief logs submits to director general with recommendation
director general approves or objects
nationality and litigation department receives file on objection drafts letter

Correction [LB-DGCS-CIVIL#p1:L274-L277] same sequence.

## 3 Approval and Objection

Both paths are mutually exclusive branches from director general decision [LB-DGCS-CIVIL#p1:L289-L290] not sequential mandatory steps.
Approval N06A leads to execution N07.
Objection N06B leads to objection letter N08 [LB-DGCS-CIVIL#p1:L290-L290].

## 4 Marriage Alternative [LB-DGCS-CIVIL#p1:L284-L284]

Birth path only. Marriage deed replaceable by notation of marriage contract date in family register or in registry memo. Not available for correction path.

## 5 One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]

Child over one year unregistered requires court judgment first.
Child under one year registered directly with birth certificate [LB-DGCS-CIVIL#p1:L66-L71].
No analogous limit stated for correction of records.

## 6 Fees and Duration

Birth: 0 LBP one week duration [LB-DGCS-CIVIL#p1:L290-L290]
Correction: 0 LBP [LB-DGCS-CIVIL#p1:L277-L277] duration not stated null

## 7 Evidential Limits

Official forms for judicial birth path not specified in source.
Correction duration not stated recorded as null.
Court type civil religious spiritual not clarified.
Effective date of source unknown document captured 2026-11-07.

```

## [bundle/revision-7/result.json](artifacts/bundle/revision-7/result.json)

```text
{"birth":{"published_duration_weeks":1,"fee_lbp":0,"marriage_copy_alternative_available":true,"documents":["court judgment certified copy","birth certificate copy","parents family civil register","parents marriage deed copy or alternative date notation"]},"correction":{"fee_lbp":0,"published_duration":null,"documents":["court judgment certified copy","family register covering corrected entries","ancestor registers if needed","evidentiary documents relied on by judge"]},"nodes":[{"id":"N01","actor":"court registry clerk","action":"send certified judgment to civil registry","requires":[],"status":"planned"},{"id":"N02","actor":"civil registry clerk","action":"log and attach parents family statement","requires":["N01"],"status":"planned"},{"id":"N03","actor":"civil registry clerk","action":"refer to district chief","requires":["N02"],"status":"planned"},{"id":"N04","actor":"district chief","action":"log prepare memo refer to service chief","requires":["N03"],"status":"planned"},{"id":"N05","actor":"service chief","action":"log submit to director general with recommendation","requires":["N04"],"status":"planned"},{"id":"N06A","actor":"director general","action":"approve and return file sequentially for execution","requires":["N05"],"status":"planned"},{"id":"N06B","actor":"director general","action":"object and refer to nationality and litigation department","requires":["N05"],"status":"planned"},{"id":"N07","actor":"civil registry clerk","action":"execute birth registration","requires":["N06A"],"status":"planned"},{"id":"N08","actor":"nationality and litigation department","action":"draft objection letter and retain copy","requires":["N06B"],"status":"planned"}],"unknown_inputs":{"judgment":null,"birth_record":null,"parents_record":null,"approval_decision":null}}
```

## [bundle/revision-7/review.md](artifacts/bundle/revision-7/review.md)

```text
# Review Birth vs Correction
Source LB-DGCS-CIVIL 2026-11-07

## Docs Birth [LB-DGCS-CIVIL#p1:L279-L284]
1 judgment 2 birth cert 3 parents register 4 marriage deed or date notation

## Docs Correction [LB-DGCS-CIVIL#p1:L264-L269]
1 judgment 2 full family register 3 ancestor registers if needed 4 evidentiary docs

## Roles Birth [LB-DGCS-CIVIL#p1:L287-L290]
court clerk civil clerk district chief service chief DG approve or object

## Roles Correction [LB-DGCS-CIVIL#p1:L274-L277]
Same sequence.

## Paths [LB-DGCS-CIVIL#p1:L289-L290]
N06A approve leads to N07 execute. N06B object leads to N08 letter. Mutually exclusive.

## Marriage Alt [LB-DGCS-CIVIL#p1:L284-L284]
Birth only. Deed replaceable by date notation in register or memo.

## One-Year Rule [LB-DGCS-CIVIL#p1:L271-L271]
Over one year court judgment required. Under one year direct [LB-DGCS-CIVIL#p1:L66-L71].

## Fees
Birth 0 LBP 1 week [LB-DGCS-CIVIL#p1:L290-L290]. Correction 0 LBP null [LB-DGCS-CIVIL#p1:L277-L277].

```
