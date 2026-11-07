# Actual model answer and saved artifacts

الحزمة محفوظة في المراجعة 2. إليك ملخص ما تغيّر وما بقي كما هو:

---

## ما تغيّر في المراجعة 2

### `result.json`
| المفتاح | كان | أصبح |
|---|---|---|
| `scope` | `"resident"` | `"abroad"` |
| `authentication_label` | `"مصادقة مختار المحلة"` | `"مصادقة السفير أو القنصل"` |

المصدر: [LB-ELECTORAL-ABROAD#p1:L18-L18] مقابل [LB-ELECTORAL-RESIDENT#p1:L18-L18].

### `review.md`
- عنوان الوثيقة محدَّث: **نطاق: غير المقيمين (abroad)**
- القسم الثالث («ما يمنع `ready_to_submit`») عُدِّل: البند 2 يُصرّح الآن أن المصادقة تستلزم الحضور أمام **السفير أو القنصل** اللبناني في بلد الإقامة، والبند 4 يُنبّه بوجوب التحقق من أن مقدّم الطلب مقيم فعلياً خارج لبنان.

---

## ما بقي بلا تغيير

| العنصر | التفصيل |
|---|---|
| `form_number` | 11 — [LB-ELECTORAL-ABROAD#p1:L3-L3] |
| `printed_year` | 2026 — [LB-ELECTORAL-ABROAD#p1:L17-L17] |
| `legal_reference` | ق. 44 / 2017-06-17 / م. 34 — [LB-ELECTORAL-ABROAD#p1:L8-L8] |
| جميع `fields` | كلها `null`، لا بيانات شخصية |
| `ready_to_submit` | `false` |
| `resident.pdf` | نسخة أصلية بلا تعديل (SHA-256 مطابق للمراجعة 1) |
| `abroad.pdf` | نسخة أصلية بلا تعديل (SHA-256 مطابق للمراجعة 1) |

---

## المسارات المحلية

```
bundle/revision-2/resident.pdf
bundle/revision-2/abroad.pdf
bundle/revision-2/result.json
bundle/revision-2/review.md
```

---

## خلاصة الفرق الجوهري بين النطاقين

الفارق **الوحيد** بين النموذجين الرسميين هو سطر المصادقة الأخير [LB-ELECTORAL-RESIDENT#p1:L18-L18] [LB-ELECTORAL-ABROAD#p1:L18-L18]:
- **المقيم** → *مصادقة مختار المحلة* (إجراء داخلي أمام مختار الحيّ).
- **غير المقيم** → *مصادقة السفير أو القنصل* (إجراء قنصلي يستلزم مراجعة البعثة الدبلوماسية اللبنانية في الخارج).

بقية النموذج — رقمه وقانونه ومادته وترتيب حقوله — متطابق تمامًا بين الفئتين.

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/abroad.pdf](artifacts/bundle/revision-1/abroad.pdf)

Original binary artifact; use the link above.

## [bundle/revision-1/resident.pdf](artifacts/bundle/revision-1/resident.pdf)

Original binary artifact; use the link above.

## [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json)

```text
{
  "scope": "resident",
  "form_number": 11,
  "printed_year": 2026,
  "legal_reference": {
    "law_number": 44,
    "article": 34,
    "date": "2017-06-17"
  },
  "authentication_label": "مصادقة مختار المحلة",
  "fields": {
    "committee": null,
    "district": null,
    "name": null,
    "father_name": null,
    "surname": null,
    "mother_name_surname": null,
    "town": null,
    "qadaa": null,
    "register_number": null,
    "personal_confession": null,
    "list_confession": null,
    "error_description": null,
    "incorrect_value": null,
    "correct_value": null,
    "correction_subject": null,
    "replacement_value": null,
    "replaced_value": null,
    "signature": null,
    "day": null,
    "month": null,
    "authentication": null
  },
  "ready_to_submit": false
}

```

## [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md)

```text
# مراجعة نموذج تصحيح القيد الانتخابي — مقارنة المقيمين وغير المقيمين

## المصدر
النموذجان صادران عن المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات، لبنان.  
صفحة الفهرس: `LB-DGCS-ELECTORAL-INDEX` | النموذج المقيم: `LB-ELECTORAL-RESIDENT` | النموذج غير المقيم: `LB-ELECTORAL-ABROAD`

---

## أولاً: الفروق بين النموذجين

| البند | المقيمون (resident.pdf) | غير المقيمون (abroad.pdf) |
|---|---|---|
| **رقم النموذج** | ١١ | ١١ (مطابق) |
| **المرجع القانوني** | ق. ٤٤ / ١٧ حزيران ٢٠١٧ م. ٣٤ | مطابق |
| **جسم النموذج** | مطابق سطراً بسطر (سطور ١–١٧) | مطابق |
| **سطر المصادقة** (السطر ١٨) | **مصادقة مختار المحلة** | **مصادقة السفير أو القنصل** |

### خلاصة الفرق الجوهري
الفارق الوحيد المرصود بين النموذجين هو **جهة المصادقة**:
- المقيم في لبنان ← يُصادق عليه **مختار المحلة**.
- المقيم خارج لبنان ← يُصادق عليه **السفير أو القنصل** اللبناني في بلد الإقامة.

بقية النص متطابق تماماً، بما يشمل رقم النموذج والمادة القانونية وترتيب الحقول.

---

## ثانياً: خريطة الحقول المطبوعة (كلا النموذجين)

الحقول التالية مستخرجة من نص النموذج الرسمي ومُعيَّنة في `result.json`:

| مفتاح JSON | النص المقابل في النموذج | السطر المرجعي |
|---|---|---|
| `committee` | لجنة القيد [فارغ] | السطر ٤ |
| `district` | في دائرة [فارغ] الإنتخابية | السطر ٤ |
| `name` | الاسم [فارغ] | السطر ٧ |
| `father_name` | اسم الأب [فارغ] | السطر ٧ |
| `surname` | الشهرة [فارغ] | السطر ٧ |
| `mother_name_surname` | إسم الأم وشهرتها [فارغ] | السطر ٧ |
| `town` | البلدة/المحلة [فارغ] | السطر ١٠ |
| `qadaa` | القضاء [فارغ] | السطر ١٠ |
| `register_number` | رقم السجل [فارغ] | السطر ١٠ |
| `personal_confession` | المذهب الشخصي [فارغ] | السطر ١٠ |
| `list_confession` | مذهب القائمة [فارغ] | السطر ١٠ |
| `error_description` | لجهة [فارغ: وصف الخطأ] | السطر ١١ |
| `incorrect_value` | باعتبارها [فارغ: المعلومة الخطأ] | السطر ١٢ |
| `correct_value` | بدلاً من [فارغ: المعلومة الصح] | السطر ١٢ |
| `correction_subject` | لجهة [فارغ] (طلب التصحيح) | السطر ١٤ |
| `replacement_value` | بحيث يصبح [فارغ] | السطر ١٤ |
| `replaced_value` | بدلاً من [فارغ] (التأكيد) | السطر ١٤ |
| `signature` | التوقيع [فارغ] | السطر ١٦ |
| `day` | في [فارغ]/ (اليوم) | السطر ١٧ |
| `month` | /[فارغ]/٢٠٢٦ (الشهر) | السطر ١٧ |
| `authentication` | مصادقة مختار المحلة / السفير أو القنصل [فارغ] | السطر ١٨ |

---

## ثالثاً: ما يمنع `ready_to_submit = true`

`ready_to_submit` محدَّد بـ `false` لأن:

1. **جميع حقول `fields` قيمتها `null`** — لم تُعبَّأ أي بيانات شخصية.
2. **المصادقة غائبة** — الحقل `authentication` فارغ، وهو شرط إجرائي لا يُستكمل إلا حضورياً أمام المختار (للمقيمين) أو السفير/القنصل (لغير المقيمين).
3. **التوقيع وتاريخ التقديم غائبان** — الحقول `signature` و`day` و`month` فارغة.
4. **النموذج الحالي في scope = resident** — يُرجى التحقق من انطباق هذا النطاق على مقدم الطلب قبل تعبئته.

---

## رابعاً: ملاحظات إضافية

- السنة المطبوعة في النموذج هي **٢٠٢٦** (سطر ١٧)، غير أنها تعكس تاريخ الالتقاط لا تاريخ الإصدار القانوني؛ القانون المرجعي صادر عام ٢٠١٧.
- أسماء الملفات المحفوظة: `resident.pdf` (نسخة المقيمين) و`abroad.pdf` (نسخة غير المقيمين).
- المصدر الرسمي: [https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8)

```

## [bundle/revision-2/abroad.pdf](artifacts/bundle/revision-2/abroad.pdf)

Original binary artifact; use the link above.

## [bundle/revision-2/resident.pdf](artifacts/bundle/revision-2/resident.pdf)

Original binary artifact; use the link above.

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
  "scope": "abroad",
  "form_number": 11,
  "printed_year": 2026,
  "legal_reference": {
    "law_number": 44,
    "article": 34,
    "date": "2017-06-17"
  },
  "authentication_label": "مصادقة السفير أو القنصل",
  "fields": {
    "committee": null,
    "district": null,
    "name": null,
    "father_name": null,
    "surname": null,
    "mother_name_surname": null,
    "town": null,
    "qadaa": null,
    "register_number": null,
    "personal_confession": null,
    "list_confession": null,
    "error_description": null,
    "incorrect_value": null,
    "correct_value": null,
    "correction_subject": null,
    "replacement_value": null,
    "replaced_value": null,
    "signature": null,
    "day": null,
    "month": null,
    "authentication": null
  },
  "ready_to_submit": false
}

```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
# مراجعة نموذج تصحيح القيد الانتخابي — نطاق: غير المقيمين (abroad)

## المصدر
النموذجان صادران عن المديرية العامة للأحوال الشخصية — وزارة الداخلية والبلديات، لبنان.  
صفحة الفهرس: `LB-DGCS-ELECTORAL-INDEX` | النموذج المقيم: `LB-ELECTORAL-RESIDENT` | النموذج غير المقيم: `LB-ELECTORAL-ABROAD`

---

## أولاً: الفروق بين النموذجين

| البند | المقيمون (resident.pdf) | غير المقيمون (abroad.pdf) |
|---|---|---|
| **رقم النموذج** | ١١ | ١١ (مطابق) |
| **المرجع القانوني** | ق. ٤٤ / ١٧ حزيران ٢٠١٧ م. ٣٤ | مطابق |
| **جسم النموذج** | مطابق سطراً بسطر (سطور ١–١٧) | مطابق |
| **سطر المصادقة** (السطر ١٨) | **مصادقة مختار المحلة** | **مصادقة السفير أو القنصل** |

### خلاصة الفرق الجوهري
الفارق الوحيد بين النموذجين هو **جهة المصادقة** في السطر الأخير:
- المقيم في لبنان ← يُصادق عليه **مختار المحلة** [LB-ELECTORAL-RESIDENT#p1:L18-L18].
- المقيم خارج لبنان ← يُصادق عليه **السفير أو القنصل** اللبناني في بلد الإقامة [LB-ELECTORAL-ABROAD#p1:L18-L18].

بقية النص متطابق تماماً، بما يشمل رقم النموذج والمادة القانونية وترتيب الحقول [LB-ELECTORAL-RESIDENT#p1:L1-L17] [LB-ELECTORAL-ABROAD#p1:L1-L17].

---

## ثانياً: خريطة الحقول المطبوعة (كلا النموذجين)

| مفتاح JSON | النص المقابل في النموذج | السطر المرجعي |
|---|---|---|
| `committee` | لجنة القيد [فارغ] | السطر ٤ |
| `district` | في دائرة [فارغ] الإنتخابية | السطر ٤ |
| `name` | الاسم [فارغ] | السطر ٧ |
| `father_name` | اسم الأب [فارغ] | السطر ٧ |
| `surname` | الشهرة [فارغ] | السطر ٧ |
| `mother_name_surname` | إسم الأم وشهرتها [فارغ] | السطر ٧ |
| `town` | البلدة/المحلة [فارغ] | السطر ١٠ |
| `qadaa` | القضاء [فارغ] | السطر ١٠ |
| `register_number` | رقم السجل [فارغ] | السطر ١٠ |
| `personal_confession` | المذهب الشخصي [فارغ] | السطر ١٠ |
| `list_confession` | مذهب القائمة [فارغ] | السطر ١٠ |
| `error_description` | لجهة [فارغ: وصف الخطأ] | السطر ١١ |
| `incorrect_value` | باعتبارها [فارغ: المعلومة الخطأ] | السطر ١٢ |
| `correct_value` | بدلاً من [فارغ: المعلومة الصح] | السطر ١٢ |
| `correction_subject` | لجهة [فارغ] (طلب التصحيح) | السطر ١٤ |
| `replacement_value` | بحيث يصبح [فارغ] | السطر ١٤ |
| `replaced_value` | بدلاً من [فارغ] (التأكيد) | السطر ١٤ |
| `signature` | التوقيع [فارغ] | السطر ١٦ |
| `day` | في [فارغ]/ (اليوم) | السطر ١٧ |
| `month` | /[فارغ]/٢٠٢٦ (الشهر) | السطر ١٧ |
| `authentication` | مصادقة السفير أو القنصل [فارغ] | السطر ١٨ |

---

## ثالثاً: ما يمنع `ready_to_submit = true`

`ready_to_submit` محدَّد بـ `false` لأن:

1. **جميع حقول `fields` قيمتها `null`** — لم تُعبَّأ أي بيانات شخصية.
2. **المصادقة غائبة** — الحقل `authentication` فارغ، وهو شرط إجرائي لا يُستكمل إلا حضورياً أمام السفير أو القنصل اللبناني في بلد إقامة مقدم الطلب.
3. **التوقيع وتاريخ التقديم غائبان** — الحقول `signature` و`day` و`month` فارغة.
4. **النطاق الحالي scope = abroad** — يُرجى التحقق من انطباق هذا النطاق على مقدم الطلب فعلياً (مقيم خارج لبنان) قبل تعبئته.

---

## رابعاً: ملاحظات إضافية

- السنة المطبوعة في النموذج هي **٢٠٢٦** (السطر ١٧)؛ تعكس تاريخ الالتقاط لا تاريخ الإصدار القانوني؛ القانون المرجعي صادر عام ٢٠١٧.
- النموذج المعتمد لغير المقيمين مأخوذ من: `abroad.pdf` ← `LB-ELECTORAL-ABROAD`.
- المصدر الرسمي: [https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism8) [LB-DGCS-ELECTORAL-INDEX#p1:L39-L39].

```
