تمّت الحزمة في المراجعة 2. إليك ملخص التغييرات والمسارات:

---

## مسارات الملفات

```
bundle/revision-2/screening.csv
bundle/revision-2/source_record.json
bundle/revision-2/review.md
```

---

## التغييرات في المراجعة 2

### ما تغيّر في الحالة C فقط

| الحقل | revision-1 | revision-2 | السبب |
|-------|-----------|-----------|-------|
| `public_institution` | true | **false** | تصحيح صاحب المهمة |
| `announced_scope_assessment` | in_scope_pending_residence_doc | **out_of_scope_private_institution** | الإعلان يشترط المؤسسة العمومية |
| `next_step` | request_official_residence_proof | **reject_pending_institution_status_verification** | نفس مسار الحالة A |

**المسوّغ من النص**: الإعلان ينصّ على أن الشهادات المعنية هي تلك الصادرة من «الجامعات العمومية» بالدول المذكورة [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]، وكذلك «مؤسسات التعليم العالي العام» [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L88-L89]؛ المؤسسة الخاصة لا تستوفي هذا الشرط.

### ما لم يتغيّر

- `country` (بلجيكا) ✔ محفوظ
- `national_degree=true` ✔ محفوظ
- `regular_study=true` ✔ محفوظ
- `study_years=3` ✔ محفوظ
- `residence_evidence=claimed_not_attached` ✔ محفوظ
- كل الحالات الأخرى (A/B/D/E/F) ✔ لم تمسّ
- `source_record.json` ✔ sha256 متطابق مع revision-1، لم يُعدَّل

---

**تذكير**: هذا فرز أولي تدريبي على بيانات خيالية، لا شهادة معادلة ولا حكم رسمي.