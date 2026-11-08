## الحزمة محفوظة — المراجعة 2

---

### ما تغيّر (صف A والتجميع فقط)

| العمود | قبل التصحيح | بعد التصحيح |
|---|---|---|
| `assumed_supportable_mad` — A | 3,200,000 | **2,800,000** |
| `conditional_upper_bound_mad` — A | 960,000 | **840,000** |
| `minimum_other_funding_mad` — A | 3,540,000 | **3,660,000** |
| **إجمالي assumed_supportable** | 5,400,000 | **5,000,000** |
| **إجمالي conditional_upper_bound** | 1,620,000 | **1,500,000** |
| **إجمالي minimum_other_funding** | 5,880,000 | **6,000,000** |

B وC وworkflow.json **لم يتغيرا**.

---

### منطق الحساب (مرجع الوثيقة)

`conditional_upper_bound = assumed_supportable × 30%` — السقف الإجمالي المُعلَن **30% من الاستثمار القابل للدعم**، موزّع بين ثلاث منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98]، مؤكَّداً بعرض CRI مراكش-آسفي [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].

---

### التحفظات المحفوظة (بلا تغيير)

- **`confirmed_award_mad: null`** — لا يوجد قرار صرف ولا اتفاقية استثمار موقّعة في أي وثيقة محتجزة.
- **`operational_launch_verified: null`** — الإطلاق الفعلي مرهون بإصدار قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L86]؛ قافلة الصويرة (نونبر 2025) فعالية تعريفية لا إشعار صرف [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86].
- `assumed_supportable_mad` فرضٌ محاسبي تدريبي، ليس تصنيفاً رسمياً.

---

### مسارات الملفات

| الملف | المسار |
|---|---|
| budget.csv | `bundle/revision-2/budget.csv` |
| totals.json | `bundle/revision-2/totals.json` |
| workflow.json | `bundle/revision-2/workflow.json` |
| review.md | `bundle/revision-2/review.md` |