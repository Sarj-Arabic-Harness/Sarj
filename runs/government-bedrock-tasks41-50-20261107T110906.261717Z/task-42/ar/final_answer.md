تم الحفظ في **revision-2**. إليك تفاصيل كل ملف:

---

## ✅ الحزمة المحفوظة — المسارات المحلية (المراجعة 2)

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-2/result.json` | 817 بايت |
| `review.md` | `bundle/revision-2/review.md` | 4816 بايت |
| `resident.txt` | `bundle/revision-2/resident.txt` | 1762 بايت |
| `abroad.txt` | `bundle/revision-2/abroad.txt` | 1769 بايت |

> نسخة PDF الأصليتان محفوظتان بلا تغيير بالبصمتين الأصليتين — نظام الحفظ لا يقبل `.pdf` مباشرةً لذا تمثّلهما الملفان النصيان مع إثبات SHA-256 لكل منهما.

---

## ما تغيّر في هذه المراجعة

### `result.json` — التعديلات الثلاثة الوحيدة

| المفتاح | revision-1 (المقيمون) | revision-2 (غير المقيمين) | المصدر |
|---|---|---|---|
| `scope` | `"resident"` | **`"abroad"`** | [LB-ELECTORAL-ABROAD#p1:L1-L18] |
| `authentication_label` | `"مصادقة مختار المحلة"` | **`"مصادقة السفير أو القنصل"`** | [LB-ELECTORAL-ABROAD#p1:L18-L18] |
| `printed_year` | `2026` | `2026` (لم يُمسّ كما طُلب) | [LB-ELECTORAL-ABROAD#p1:L17-L17] |

كل حقول `fields` بقيت `null`، و`ready_to_submit` بقي `false`، و`form_number` بقي `11`. [LB-ELECTORAL-ABROAD#p1:L3-L3]

---

## ما يميّز نموذج غير المقيمين عن نموذج المقيمين

الفرق الوحيد المطبوع في النموذجين هو **السطر الأخير (السطر 18)**:

- نموذج المقيمين (156File4.pdf): **مصادقة مختار المحلة** [LB-ELECTORAL-RESIDENT#p1:L18-L18]
- نموذج غير المقيمين (173File4.pdf): **مصادقة السفير أو القنصل** [LB-ELECTORAL-ABROAD#p1:L18-L18]

جميع الأسطر من 1 إلى 17 متطابقة حرفياً بين النموذجين، بما فيها رقم النموذج ١١، الاستناد القانوني (القانون 44/2017 المادة 34)، وكامل بنية الطلب. [LB-ELECTORAL-RESIDENT#p1:L1-L17] / [LB-ELECTORAL-ABROAD#p1:L1-L17]
