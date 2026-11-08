الحزمة محفوظة كمراجعة 2. إليك ملخص كامل لما تغيّر وما بقي ثابتاً:

---

## ✅ المراجعة 2 — الملفات المحدَّثة

**المسارات:**
```
bundle/revision-2/budget.csv
bundle/revision-2/totals.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```

---

## التغييرات في صف A والتجميع

| الحقل | rev-1 (القديم) | rev-2 (المحدَّث) | المتأثر |
|---|---|---|---|
| `assumed_supportable_mad` A | 3 200 000 | **2 800 000** | صف A فقط |
| `conditional_upper_bound_mad` A | 960 000 | **840 000** | = 2 800 000 × 30% [MA-SME-2026-PLAN#p1:L97-L98] |
| `minimum_other_funding_mad` A | 3 540 000 | **3 660 000** | = 4 500 000 − 840 000 |
| **مجموع assumed_supportable** | 5 400 000 | **5 000 000** | تجميع |
| **مجموع conditional_upper_bound** | 1 620 000 | **1 500 000** | تجميع |
| **مجموع minimum_other_funding** | 5 880 000 | **6 000 000** | تجميع |

**ثوابت لم تتغير:** `total_investment_mad` لـ A = 4 500 000، وصفّا B وC بالكامل، ومجموع الاستثمار الكلي = 7 500 000.

---

## ما لم يتغير من التحفظات

- **`confirmed_award_mad`: `null`** — لا اتفاقية استثمار ولا قرار صرف في المصادر. التصريح صريح: تحويل المنح يأتي بعد إبرام الاتفاقيات [MA-SME-2026-PLAN#p1:L87-L88].
- **`operational_launch_verified`: `false`** — القافلة آلية تعريفية لا دليل صرف [MA-SME-REGIONAL-GUIDANCE#p1:L109].
- **`announced_combined_cap_percent`: 30** — ثابت بنص المصدرين، وهو سقف إجمالي للمنح الثلاث مجتمعةً لا ثلاثة سقوف مستقلة [MA-SME-2026-PLAN#p1:L97-L98].
- نسبة كل منحة منفردة وشروط الأهلية التفصيلية **لا تزال غير منشورة** في المصادر المتاحة.
- قيم `assumed_supportable_mad` فروض محاسبية خيالية تدريبية، لا تصنيف رسمي للكلفة المؤهَّلة.