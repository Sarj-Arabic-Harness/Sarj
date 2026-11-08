جميع الملفات محفوظة ومتحقق منها. إليك الإجابة الكاملة:

---

## نتائج التصحيح المعتمد

### التغيير المطبَّق
EXTRA: 14,000 ← **26,000 ريال** (توريد إضافي مستقل في 2026-11، مُدرج مع F01 لا بديلاً عنه).

---

## الحساب المُعاد

### نافذة الماضي — 2025-11-01 إلى 2026-10-31
*(لم تتغير)*

| السجل | الحكم | المبلغ (ريال) |
|---|---|---|
| A01–A12 | past | 12 × 28,000 = **336,000** |
| OLD | outside | 0 — يقع في 2025-10 خارج النافذة [SA-VAT-REGULATIONS#p7:L14-L15] |
| OWNER | excluded | 0 — تمويل مالك، لا توريد [SA-PROFESSIONAL-VAT-GUIDE#p10:L12-L13] |
| LOAN | excluded | 0 — أصل قرض، لا توريد [SA-PROFESSIONAL-VAT-GUIDE#p10:L12-L13] |

**past_taxable_sar = 336,000 < 375,000 → past_mandatory = false** [SA-VAT-REGULATIONS#p7:L13-L19]

---

### نافذة التوقع — 2026-11-01 إلى 2027-10-31
*(مُعدَّلة)*

| السجل | الحكم | المبلغ (ريال) |
|---|---|---|
| F01–F12 | future | 12 × 30,000 = 360,000 |
| EXTRA | future | **26,000** (مستقل عن F01، كلاهما في 2026-11) |
| **المجموع** | | **386,000** |

**future_taxable_sar = 386,000 > 375,000 → future_mandatory = true** [SA-VAT-REGULATIONS#p7:L23-L32]

---

## القرار المُعدَّل

| الحقل | القيمة |
|---|---|
| past_mandatory | **false** |
| future_mandatory | **true** ← تغيّر |
| voluntary_available | **false** ← تغيّر (يقوم الإلزام فلا اختياري) [SA-VAT-REGULATIONS#p8:L34-L37] |
| actual_registration | false |

**الواجب والمهلة:** يُفعَّل اختبار التوقع (المادة الرابعة) في نهاية أكتوبر 2026. مهلة تقديم طلب التسجيل **30 يوماً** من 2026-10-31، أي حتى **2026-11-30** [SA-VAT-REGULATIONS#p7:L28-L30]. تاريخ نفاذ التسجيل: **2026-11-01** [SA-VAT-REGULATIONS#p7:L31-L32].

---

## مسارات الملفات المحفوظة

| الملف | المسار | المراجعة |
|---|---|---|
| `result.json` | `bundle/revision-8/result.json` | 8 |
| `audit.csv` | `bundle/revision-6/audit.csv` | 6 |
| `review.md` | `bundle/revision-7/review.md` | 7 |