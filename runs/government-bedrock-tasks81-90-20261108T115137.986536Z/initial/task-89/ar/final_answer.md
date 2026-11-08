الحزمة محفوظة. إليك ملخص كامل لما تغيّر وما بقي ثابتاً:

---

## ملخص التحديث — المراجعة 2

### ما تغيّر في صف A فقط

| العمود | قبل | بعد | الفرق |
|--------|-----|-----|-------|
| `assumed_supportable_mad` | 3,200,000 | **2,800,000** | −400,000 |
| `conditional_upper_bound_mad` | 960,000 | **840,000** | −120,000 |
| `minimum_other_funding_mad` | 3,540,000 | **3,660,000** | +120,000 |
| `total_investment_mad` | 4,500,000 | **4,500,000** | ثابت ✓ |

> الحساب: 2,800,000 × 30% = **840,000** بحسب [MA-SME-2026-PLAN#p1:L97-L98]
> الحد الأدنى للتمويل الآخر: 4,500,000 − 840,000 = **3,660,000**

---

### ما تغيّر في الإجماليات (`totals.json`)

| الحقل | قبل | بعد |
|-------|-----|-----|
| `assumed_supportable_mad` | 5,400,000 | **5,000,000** |
| `conditional_upper_bound_mad` | 1,620,000 | **1,500,000** |
| `minimum_other_funding_mad` | 5,880,000 | **6,000,000** |
| `total_investment_mad` | 7,500,000 | **7,500,000** ثابت |
| `confirmed_award_mad` | null | **null** محتفظ ✓ |
| `operational_launch_verified` | false | **false** محتفظ ✓ |

---

### ما لم يتغير

- **صفا B وC** في `budget.csv` — لم يُمسّا
- **`workflow.json`** — مطابق بالبايتات للمراجعة 1 (sha256 متطابق)
- **جميع الاستشهادات والتحفظات** محتفظ بها في `review.md` وتشمل إضافة سطر سجل التعديل وعلامة ★ على الصف المعدَّل في الجدول مع القيم القديمة مشطوبةً

---

### التحفظات المُصانة
- `conditional_upper_bound_mad`: حدٌّ شرطي نظري منسوب إلى الإعلان، **لا مبلغ منحة مستحقة** [MA-SME-2026-PLAN#p1:L97-L98]
- `confirmed_award_mad = null`: لا اتفاقية استثمار مُبرمة ولا قرار صرف مُثبت
- `operational_launch_verified = false`: الإطلاق الفعلي مرتقب 2026 [MA-SME-2026-PLAN#p1:L85-L88]، والقافلة حدث تعريفي لا صرف منح [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]

---

### المسارات المحفوظة (المراجعة 2)
```
bundle/revision-2/budget.csv
bundle/revision-2/totals.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```