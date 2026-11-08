تم التحقق الكامل. إليك ملخص ما جرى:

---

## ما تم في المراجعة 2

### الحقلان المُصحَّحان فقط
| الحقل | القيمة القديمة (م.1) | القيمة الجديدة (م.2) |
|---|---|---|
| `responsiples[0][email]` | `fadi@f.example` | **`quality@f.example`** |
| `branches[0][certifications][0][expire_date]` | `2027-11-30` | **`2027-12-31`** |

جميع الحقول الأخرى محتفظة بقيمها كاملةً ولم تُمسّ، بما فيها:
- بريد ليلى أمين: `layla@f.example` ✔
- رقم الشهادة: `0019507` ✔
- باقي بيانات الشركة والمسؤول والفرع ✔

---

## مسارات الحزمة المحفوظة (المراجعة 2)

| الملف | المسار |
|---|---|
| النموذج المُصدَّر | `bundle/revision-2/draft.html` |
| لقطة الحقول | `bundle/revision-2/fields.json` |
| تقرير المراجعة | `bundle/revision-2/review.md` |

---

## تذكير بالمرفقات المفقودة (لا تزال تمنع الإرسال)

الحقول الستة التالية `required: true` في DOM النموذج [EG-INSPECTION-COMPANY#p1:L188-L222] ولا تتوفر لها ملفات في الحالة الخيالية:

1. `company_logo` — شعار الشركة
2. `applicant_position_approve_img` — صورة عقد التفويض
3. `applicant_national_id_f_img` — بطاقة الرقم القومي / جواز السفر
4. `branches[0][legal_entity_img]` — وثيقة الكيان القانوني للفرع
5. `branches[0][certifications][0][img]` — صورة الشهادة (PDF)
6. `branches[0][certifications][0][accr_areas_file]` — ملف مجالات الاعتماد (PDF)