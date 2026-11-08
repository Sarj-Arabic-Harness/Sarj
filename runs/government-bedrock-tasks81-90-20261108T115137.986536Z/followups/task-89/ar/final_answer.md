الحزمة محفوظة. إليك ملخص التعديلات وكل ما تم:

---

## ما تغيّر في المراجعة 2

### صف A فقط — الحسابات المعدَّلة

| الحقل | القيمة السابقة (م1) | القيمة المعدَّلة (م2) | المنطق |
|-------|--------------------|-----------------------|--------|
| `assumed_supportable_mad` | 3 200 000 | **2 800 000** | تصحيح الفرض المحاسبي التدريبي |
| `conditional_upper_bound_mad` | 960 000 | **840 000** | 2 800 000 × 30% [MA-SME-2026-PLAN#p1:L97-L98] |
| `minimum_other_funding_mad` | 3 540 000 | **3 660 000** | 4 500 000 − 840 000 |

### سطر TOTALS المعدَّل

| الحقل | م1 | م2 | الفرق |
|-------|-----|-----|--------|
| `assumed_supportable_mad` | 5 400 000 | **5 000 000** | −200 000 |
| `conditional_upper_bound_mad` | 1 620 000 | **1 500 000** | −120 000 |
| `minimum_other_funding_mad` | 5 880 000 | **6 000 000** | +120 000 |
| `total_investment_mad` | 7 500 000 | **7 500 000** | ثابت |

B وC بدون أي تغيير.

---

## ما بقي ثابتاً بلا تغيير

- **workflow.json:** عقد N1–N5 بحالة `planned` مستمدة من [MA-SME-2026-PLAN#p1:L87-L90]
- **review.md:** كلا ادعاءَي المسوّد مرفوضان بنفس الأسانيد
- **`confirmed_award_mad: null`** — لا اتفاقية ولا صرف [MA-SME-2026-PLAN#p1:L87-L88]
- **`operational_launch_verified: false`** — قرارات التطبيق لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]
- **`announced_combined_cap_percent: 30`** — مثبت في [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]
- جميع التحفظات محفوظة: لا سقف مطلق بالدرهم، لا نسب فردية للمنح، المراجعة البشرية معلّقة، الفروض ليست تصنيفاً رسمياً

---

## المسارات

```
bundle/revision-2/budget.csv
bundle/revision-2/totals.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```