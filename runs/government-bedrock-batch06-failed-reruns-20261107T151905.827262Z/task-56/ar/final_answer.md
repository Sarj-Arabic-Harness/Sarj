الحفظ مؤكد — المراجعة 2. إليك ملخص ما تم:

---

## ما تغيّر في هذه المراجعة

### النطاق الأساسي ← `addition` (بدلاً من `replacement`)
المصدر الحاكم الآن هو بطاقة **QA-ADD-COMPANION** وحدها:

| الحقل | القيمة | الدليل |
|---|---|---|
| `scope` | `"addition"` | [QA-ADD-COMPANION#p1:L25-L25] |
| `published_days` | `18` | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | `80` | "ساعة و20 دقيقة" = 60+20 [QA-ADD-COMPANION#p1:L39-L39] |
| `valid_treatment_approval_required` | `true` | [QA-ADD-COMPANION#p1:L32-L32] |
| `medical_report_listed` | `true` | [QA-ADD-COMPANION#p1:L29-L29] |
| `published_min_age` | `null` | لم تنشر البطاقة حدّ سن |
| `published_max_age` | `null` | لم تنشر البطاقة حدّ سن |
| `published_chronic_medication_months` | `null` | لم تُذكر في هذه البطاقة |
| `requirements` | شرط واحد فقط: موافقة سارية | [QA-ADD-COMPANION#p1:L32-L32] |
| `service_fee_qar` | `0` | [QA-ADD-COMPANION#p1:L34-L34] |

### ما احتُفظ به بلا تغيير
- **`reimbursement`** ← بيانات بطاقة QA-OVERSEAS-REIMBURSE كاملة (28 يوم + 35 دقيقة، 7 وثائق، تصديق دبلوماسي) [QA-OVERSEAS-REIMBURSE#p1:L37-L45]
- **`escort_note.medical_escort_on_return_service`** ← بطاقة QA-MEDICAL-ESCORT (18 يوم + 75 دقيقة) [QA-MEDICAL-ESCORT#p1:L38-L38]
- **`escort_note.replacement_service`** ← بطاقة QA-REPLACE-COMPANION نُقلت إلى escort_note للمقارنة (2 يوم + 45 دقيقة، شروط السن والقرابة والصحة) [QA-REPLACE-COMPANION#p1:L31-L43]
- **`unknown_inputs`** ← جميع القيم `null`

### المسارات المحلية
```
bundle/revision-2/result.json
bundle/revision-2/review.md
```
