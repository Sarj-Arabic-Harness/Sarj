# Actual API answer and saved artifacts

Task30 · tools-ar · termination: `final`

This is actual hosted-model output, not the private reference answer. Automatic findings and human review are separate.

[Exact API walkthrough](api_walkthrough.md) · [Raw API exchanges](api_calls/) · [Original evaluation](evaluation.pending.json) · [Blank human review](review.template.json) · [Frozen inputs](inputs/)

## Full final answer

تم الحفظ بنجاح. إليك ملخص كامل:

---

## النتيجة: 4 ملفات محفوظة في `bundle/revision-1/`

| المسار | الحجم | الوصف |
|---|---|---|
| `bundle/revision-1/circular.pdf` | 5.57 MB | الدورية الأصلية كاملة (14 صفحة) |
| `bundle/revision-1/receipt_draft.json` | 1.7 KB | مسودة الوصل برمجياً |
| `bundle/revision-1/printed_examples.csv` | 197 B | أمثلة الجدول المطبوعة |
| `bundle/revision-1/review.md` | 12.5 KB | شرح المعاني والآجال والجهات والحواشي |

---

## شرح ما تم بناءً على الوثيقة

### `receipt_draft.json`
النموذج مستخرج من **الملحق رقم 4** من الدورية [MA-SRC-CIRCULAR-D2794#p14:1-33]. يحتوي على أربعة مفاتيح رئيسية:

- **`header`**: يمثّل رأس الوصل المطبوع: المملكة المغربية، وزارة الداخلية، ولاية الجهة، العمالة/الإقليم، الجماعة الترابية، عنوان الاستمارة، ورمز التعريف — كل القيم `null` لأنه نموذج فارغ.
- **`document_rows`**: فارغة `[]` — لا يوجد ملف طلب حقيقي.
- **`administrative`**: جميع الحقول الإدارية (اسم المرتفق، رمز القرار، التاريخ، الآجال، حالة سكوت الإدارة، جهات اللجوء) قيمتها `null`.
- **`issued`**: `false` — المسودة غير صادرة.

### `printed_examples.csv`
تُنقل الصفوف التوضيحية الثلاثة المطبوعة في النموذج [MA-SRC-CIRCULAR-D2794#p14:15-17] بأعمدتها الأربعة كما وردت:
- صف 1: `X` في عمود *مودع*
- صف 2: `X` في عمود *يمكن الحصول عليه خارجياً بترخيص*
- صف 3: `X` في عمود *ناقص على المرتفق استكماله خلال 30 يوماً*

### `review.md` — أبرز ما يشرحه
1. **معاني الأعمدة الثلاثة** في جدول الوثائق وما يترتب على كل خانة.
2. **الحواشي الأربع** (`¹ ² ³ ⁴`) بنصها الكامل ومعناها العملي [MA-SRC-CIRCULAR-D2794#p14:30-33].
3. **العلامة `**`** الواردة بعنوان الاستمارة: تشير إلى أن بيانات القرار تُؤخذ حصراً من بوابة idarati.ma [MA-SRC-CIRCULAR-D2794#p14:28].
4. **العلامة `***`** الخاصة بعمود الاسترداد الإداري: معلّقة على نص تنظيمي لم يصدر بعدُ حتى تاريخ الدورية وفقاً للمادة 23 [MA-SRC-CIRCULAR-D2794#p14:29].
5. **الآجال الكاملة**: 30 يوماً للقرارات الاستثمارية / 60 يوماً لغيرها / تمديد مرة واحدة فقط [MA-SRC-CIRCULAR-D2794#p1:22-23]، وآجال الطعن (7 أيام + 10 أيام للجهة التالية في مسار الموافقة الضمنية؛ 30 يوماً + 15 يوماً في مسار الطعن العادي) [MA-SRC-CIRCULAR-D2794#p2:4-13].
6. **تحذير** صريح: لا يؤكد الملف أن كل حكم ما زال سارياً، إذ يستلزم التحقق من الجريدة الرسمية اللاحقة.

## Actual saved versions

### Revision 1

- [bundle/revision-1/circular.pdf](artifacts/bundle/revision-1/circular.pdf)
- [bundle/revision-1/printed_examples.csv](artifacts/bundle/revision-1/printed_examples.csv)
- [bundle/revision-1/receipt_draft.json](artifacts/bundle/revision-1/receipt_draft.json)
- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md)
