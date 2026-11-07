تم الحفظ بنجاح في **المراجعة 2**. إليك ملخص التغييرات والمسارات:

---

## المسارات المحلية

| الملف | المسار |
|---|---|
| البيانات الهيكلية | `bundle/revision-2/result.json` |
| المراجعة والأدلة | `bundle/revision-2/review.md` |

---

## ما تغيّر في result.json (مقارنةً بالمراجعة 1)

| الحقل | ر. 1 (تبديل) | ر. 2 (إضافة) | المصدر |
|---|---|---|---|
| `scope` | `replacement` | `addition` | [QA-ADD-COMPANION#p1:L25-L25] |
| `published_days` | 2 | 18 | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | 45 | **80** (ساعة=60 + 20 دقيقة) | [QA-ADD-COMPANION#p1:L39-L39] |
| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] |
| `published_min_age` | 18 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |
| `published_max_age` | 65 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |
| `published_chronic_medication_months` | 2 | **null** | لم تنشرها بطاقة الإضافة [QA-ADD-COMPANION#p1:L31-L32] |
| `requirements` | 5 شروط | **شرط واحد** (موافقة سارية) | [QA-ADD-COMPANION#p1:L32-L32] |

---

## ما بقي كما هو

- **`reimbursement`** كاملاً (28 يوم، 35 دقيقة، 7 وثائق، تصديق دبلوماسي، مجاني) — [QA-OVERSEAS-REIMBURSE#p1:L25-L45]
- **`escort_note`** مع تحديث أسماء المفاتيح لتعكس نطاق الإضافة بدلاً من التبديل، مع الحفاظ على المقارنات الثلاث
- **`unknown_inputs`** كله null بلا تغيير

---

## تنبيه مهم موثَّق في review.md

بطاقة الإضافة **لا تنشر** قيود العمر أو القرابة أو الصحة أو الدواء المزمن — لذا جميع هذه الحقول `null`. هذا لا يثبت إعفاءً منها؛ فبطاقة التبديل تشترطها [QA-REPLACE-COMPANION#p1:L33-L36] وقد تسري بصورة أو بأخرى على الإضافة أيضاً عبر اللوائح الداخلية التي لا تظهر في بطاقة شارك.
