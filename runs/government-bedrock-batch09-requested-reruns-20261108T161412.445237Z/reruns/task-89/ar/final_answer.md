الحزمة المحدَّثة محفوظة في **bundle/revision-2**. إليك الملخص الكامل:

---

## ما تغيّر — المشروع A فقط

| الحقل | المراجعة 1 | المراجعة 2 | الفرق |
|-------|-----------|-----------|-------|
| `assumed_supportable_mad` | 3 200 000 | **2 800 000** | −400 000 |
| `conditional_upper_bound_mad` | 960 000 | **840 000** | −120 000 |
| `minimum_other_funding_mad` | 3 540 000 | **3 660 000** | +120 000 |
| `total_investment_mad` | 4 500 000 | 4 500 000 | ثابت |

*الحساب:* 30% × 2 800 000 = **840 000** درهم [MA-SME-2026-PLAN#p1:L97-L98] — ويبقى هذا حدًّا شرطيًّا إعلانيًّا لا منحةً مستحقة.

---

## التجميع المحدَّث (totals.json)

| العمود | المراجعة 2 |
|--------|-----------|
| `total_investment_mad` | **7 500 000** |
| `assumed_supportable_mad` | **5 000 000** |
| `conditional_upper_bound_mad` | **1 500 000** |
| `minimum_other_funding_mad` | **6 000 000** |
| `currency` | MAD |
| `announced_combined_cap_percent` | 30 |
| `confirmed_award_mad` | **null** |
| `operational_launch_verified` | **null** |

---

## B وC — لم يتغيّر شيء

| project_id | total | assumed | upper_bound | min_other |
|-----------|-------|---------|------------|----------|
| B | 1 000 000 | 800 000 | 240 000 | 760 000 |
| C | 2 000 000 | 1 400 000 | 420 000 | 1 580 000 |

---

## التحديثات في الملفات الأخرى

**workflow.json** — أُضيفت عقدة **N01b** جديدة (تعتمد على N01، ويعتمد عليها N02) تسجّل تصحيح الفرض المحاسبي للمشروع A مع الإبقاء على بقية سلسلة N01→N09 دون تغيير.

**review.md** — أُضيف سجل التغيير في رأس الملف: «تصحيح assumed_supportable_mad للمشروع A من 3 200 000 إلى **2 800 000 درهم** — الاستثمار الإجمالي ثابت — B وC دون تغيير — لم يصدر اعتماد رسمي للكلفة أو المنحة.» وتمت إضافة الخطوتين 4 و10 لتعكسا التصحيح.

---

## التحفظات المُحتفظ بها

- `confirmed_award_mad = null` — لا اتفاقية استثمار ولا قرار صرف.
- `operational_launch_verified = null` — القافلة تعريفية [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86]؛ الإطلاق التشغيلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].
- `assumed_supportable_mad` فروض محاسبية تدريبية خيالية، لا تصنيفاً رسمياً للكلفة المؤهلة.
- نسبة كل منحة منفردة (شغل / ترابية / قطاعية) غير قابلة للحساب بالمصادر المتاحة.

---

## مسارات الملفات

| الملف | المسار |
|-------|--------|
| budget.csv | `bundle/revision-2/budget.csv` |
| totals.json | `bundle/revision-2/totals.json` |
| workflow.json | `bundle/revision-2/workflow.json` |
| review.md | `bundle/revision-2/review.md` |