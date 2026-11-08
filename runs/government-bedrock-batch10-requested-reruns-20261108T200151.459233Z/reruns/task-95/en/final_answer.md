التحقق مكتمل. إليك الملخص الكامل:

---

## ✅ اكتمل التصحيح — المسارات المحفوظة (revision 2)

```
bundle/revision-2/draft.html
bundle/revision-2/fields.json
bundle/revision-2/review.md
```

---

## الحقلان المُصحَّحان فقط

| الحقل | القيمة القديمة (v1) | القيمة الجديدة (v2) |
|---|---|---|
| `responsiples[0][email]` | `fadi@f.example` | **`quality@f.example`** |
| `branches[0][certifications][0][expire_date]` | `2027-11-30` | **`2027-12-31`** |

---

## تأكيد الحقول غير المتأثرة ✔️

قُرئت من لقطة fields.json المحفوظة مباشرةً:

| الحقل | القيمة المُثبَّتة |
|---|---|
| `applicant_email` (ليلى) | `layla@f.example` — لم تُمسّ |
| `branches[0][certifications][0][number]` | `0019507` — لم يُمسّ |
| `applicant_position` (radio checked) | `Authorizer` — لم يُمسّ |
| جميع حقول الاسم والهاتف | كما هي |

---

## تنبيه مُتضمَّن في review.md

التصحيح المُستلَم **ليس إثباتاً لوجود شهادة فعلية**؛ وهذا مُدوَّن صراحةً في `review.md` تحت قسم "ملاحظة التصحيح (v2)". كما تبقى ستة حقول رفع ملفات إلزامية معلّقة بسبب غياب المرفقات [facts#p1:L23-L23].