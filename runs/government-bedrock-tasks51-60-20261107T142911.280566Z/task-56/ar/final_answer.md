الحزمة المراجعة 4 مكتملة وتحتوي على كلا الملفين. إليك ملخص كامل:

---

## ✅ الحزمة محفوظة — المراجعة 4

### المسارات المحلية
| الملف | المسار |
|-------|--------|
| result.json | `bundle/revision-4/result.json` |
| review.md | `bundle/revision-4/review.md` |

---

## ما تغيّر بالضبط عن المراجعة السابقة

| الحقل | قبل (replacement) | بعد (addition) | الدليل |
|-------|-------------------|----------------|--------|
| `scope` | `"replacement"` | `"addition"` | [QA-ADD-COMPANION#p1:L25-L25] |
| `published_days` | 2 | 18 | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | 45 | 80 | [QA-ADD-COMPANION#p1:L39-L39] — ساعة (60د) + 20د = 80د |
| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] — تقرير طبي مذكور صراحةً |
| `published_min_age` | 18 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |
| `published_max_age` | 65 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |
| `published_chronic_medication_months` | 2 | **null** | بطاقة الإضافة لا تنشر اشتراط الدواء |
| `requirements` | 5 اشتراطات | **اشتراط واحد** فقط: موافقة علاجية سارية | [QA-ADD-COMPANION#p1:L32-L32] |
| `escort_note.replacement` | غائب (كان هو النطاق) | **أُضيف** بكامل بياناته من QA-REPLACE-COMPANION | [QA-REPLACE-COMPANION#p1:L29-L43] |

---

## ما بقي بلا تغيير
- **`reimbursement`**: كامل — 28 يوم و35 دقيقة، 7 وثائق، تصديق دبلوماسي مطلوب — [QA-OVERSEAS-REIMBURSE#p1:L29-L45]
- **`escort_note.medical_escort_on_return`**: 18 يوم و75 دقيقة، تقرير طبي — [QA-MEDICAL-ESCORT#p1:L29-L38]
- **`unknown_inputs`**: جميع الحقول null — لا بيانات أشخاص
- **`service_fee_qar`**: 0 — [QA-ADD-COMPANION#p1:L34-L34]
