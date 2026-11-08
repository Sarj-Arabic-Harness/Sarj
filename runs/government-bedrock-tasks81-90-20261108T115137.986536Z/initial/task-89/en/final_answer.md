## ملخص التحديث — الحزمة المحفوظة (revision-2)

---

### ما تغيّر: صف A فقط

| العمود | القيمة القديمة (v1) | القيمة الجديدة (v2) | الأساس |
|---|---|---|---|
| `assumed_supportable_mad` | 3,200,000 | **2,800,000** | تصحيح المستخدم — فرض محاسبي تدريبي |
| `conditional_upper_bound_mad` | 960,000 | **840,000** | 2,800,000 × 30% [MA-SME-2026-PLAN#p1:L97-L98] |
| `minimum_other_funding_mad` | 3,540,000 | **3,660,000** | 4,500,000 − 840,000 |
| `total_investment_mad` | 4,500,000 | 4,500,000 | **ثابت** |

---

### التجميع المحدَّث (totals.json)

| العمود | v1 | v2 |
|---|---|---|
| `total_investment_mad` | 7,500,000 | **7,500,000** (ثابت) |
| `assumed_supportable_mad` | 5,400,000 | **5,000,000** |
| `conditional_upper_bound_mad` | 1,620,000 | **1,500,000** |
| `minimum_other_funding_mad` | 5,880,000 | **6,000,000** |
| `confirmed_award_mad` | null | **null** (محفوظ) |
| `operational_launch_verified` | null | **null** (محفوظ) |

---

### ما لم يتغيّر
- **B وC:** أرقامهما مطابقة لـ v1 بلا أي تعديل.
- **workflow.json:** العقد السبع محفوظة دون تغيير (التصحيح المحاسبي لا يؤثر على مسار العمل الإجرائي).
- جميع التحفظات القانونية والمنهجية محفوظة في review.md وtotals.json:
  - لم يصدر اعتماد رسمي للكلفة أو المنحة (تصريح المستخدم مُدرَج في notes) .
  - القافلة حدث تعريفي لا إثبات صرف [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90].
  - سقف الثلاثين بالمئة يُطبَّق على `assumed_supportable_mad` لا على الاستثمار الإجمالي مباشرةً [MA-SME-2026-PLAN#p1:L97-L98].

---

### المسارات
```
bundle/revision-2/budget.csv
bundle/revision-2/totals.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```