تمّ الحفظ بنجاح. فيما يلي ملخص كامل لكل ما تغيّر وما بقي ثابتاً:

---

## ملخص التصحيح — المراجعة 2

### ما تغيّر: صف A فقط

| العمود | القيمة القديمة | القيمة الجديدة | السبب |
|---|---|---|---|
| `assumed_supportable_mad` | 3,200,000 | **2,800,000** | تصحيح الفرض المحاسبي التدريبي |
| `conditional_upper_bound_mad` | 960,000 | **840,000** | 2,800,000 × 30% |
| `minimum_other_funding_mad` | 3,540,000 | **3,660,000** | 4,500,000 − 840,000 |

نسبة الدعم المُعلَنة 30% مستمرة من المصدر الرسمي [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104] — لم تتغير.

### ما تغيّر في totals.json (التجميع)

| المفتاح | القيمة القديمة | القيمة الجديدة |
|---|---|---|
| `assumed_supportable_mad` | 5,400,000 | **5,000,000** |
| `conditional_upper_bound_mad` | 1,620,000 | **1,500,000** |
| `minimum_other_funding_mad` | 5,880,000 | **6,000,000** |
| `total_investment_mad` | 7,500,000 | **7,500,000** (ثابت) |
| `announced_combined_cap_percent` | 30 | **30** (ثابت) |
| `confirmed_award_mad` | null | **null** (محتفظ به) |
| `operational_launch_verified` | null | **null** (محتفظ به) |

### ما لم يتغيّر

- **صفا B و C**: أرقامهما كما هي تماماً.
- **workflow.json**: العقد الثماني وتبعياتها كما هي — لا تغيير في المنطق.
- **التحفظات في review.md**: محتفظ بها كاملة؛ أُضيف تحفظ رابع (بند د) في القسم 4.1 يوثّق أن قيمة `assumed_supportable_mad` للمشروع A هي فرض تدريبي مصحَّح ولم يصدر اعتماد رسمي لها ولا للمنحة المنبثقة عنها.

### المسارات المحفوظة
```
bundle/revision-2/budget.csv
bundle/revision-2/totals.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```