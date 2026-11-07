كلا الملفين محفوظان بنجاح ومحتواهما صحيح. إليك الملخص الكامل.

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-1/result.json` | 9,549 بايت |
| `review.md` | `bundle/revision-1/review.md` | 10,047 بايت |

---

## شرح ما بُني وكيف استُخلص من الوثيقة

### 📋 filing_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `tax_registration_number_mandatory` | `false` | المنظومة للمسجَّل وغير المسجَّل [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |
| `cancel_after_submission` | `false` | «الطلب المقدَّم لا يمكن إلغاؤه» [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |
| `replace_attachment_after_submission` | `false` | استبدال المرفق قبل التقديم **فقط** [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |
| `contract_format` | `"PDF"` | عقود البيع بصيغة PDF فقط [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |

### 💰 tax_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `stated_percent` | `2.5` | 2.5% من إجمالي مبلغ البيع [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |
| `final_before_audit` | `false` | قيمة الضريبة تتحدد بنتيجة الفحص [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |

### 💳 payment_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `partial_payment_allowed` | `true` | السداد الجزئي مسموح [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |
| `penalty_after_full_principal` | `true` | الغرامة بعد سداد الأساسي كلياً [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |
| `retry_immediately_after_debit` | `false` | لا تكرر فوراً بعد الخصم [EG-ETA-PROPERTY-FAQ#p23:L7-L11] |

### 🏆 clearance_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `payment_alone_sufficient` | `false` | أربعة شروط مجتمعة [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |
| `incorrect_certificate_usable` | `false` | لا تعتمد عليها رسمياً [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |
| `verification_identifiers` | `["clearance_number","seller_national_id","buyer_national_id"]` | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |

---

### 🗺️ nodes — خريطة المسار (21 عقدة)

```
N01 → N02 → N03 → N04 → N05 → N06 → N07 → N08 → N09
                                                      ↓ (بدون فحص)
                                              N10_A → N10_B → N10_C → N10_D(اختياري)
                                                                  ↓
                                              N11 ← ← ← ← ← ← ← ← (بالفحص أو بدونه)
                                                ↓
                                              N12 → N13(بوابة خصم بدون تحديث) → N14
                                                                                    ↓
                                                                                  N15 → N16
                                                                                    ↓
                                                                                  N17 → N18 → N19 → N20
                                                                                                  ↘ N21(بوابة تصحيح الشهادة)
```

**نقاط عدم الرجوع الحرجة:**
- **G-SUBMIT (N06→N07):** لا إلغاء، لا استبدال مرفقات [EG-ETA-PROPERTY-FAQ#p14:L8-L10]
- **G-DEBIT-NO-UPDATE (N12→N13):** خصم دون تحديث = **لا تكرر الدفع** [EG-ETA-PROPERTY-FAQ#p23:L7-L11]
- **G-CERT-INCORRECT (بعد N19):** شهادة خاطئة = لا استخدام رسمي [EG-ETA-PROPERTY-FAQ#p27:L5-L5]

---

### ⚠️ حدود التغطية وما لم يُحسم

1. **التغطية الجغرافية:** القاهرة والجيزة والقليوبية والإسكندرية فقط حالياً [EG-ETA-PROPERTY-FAQ#p5:L12-L12] — وتُلاحَظ إشارة الغلاف إلى «القاهرة الكبرى والإسكندرية» [EG-ETA-PROPERTY-FAQ#p2:L6-L6] بدون ذكر القليوبية والجيزة صراحةً في موضع آخر.
2. **اختلاف تسمية الإصدار:** الغلاف «الإصدار — أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] والخاتمة «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5] — لا يوجد إصدار 1.0 للمقارنة.
3. **معايير إحالة الفحص التفصيلية:** لم تُكشف في الدليل [EG-ETA-PROPERTY-FAQ#p14:L5-L5] — محفوظة في `unknown_inputs`.
4. **جداول الغرامات:** تُحال إلى القانون 91/2005 دون تفاصيل عددية [EG-ETA-PROPERTY-FAQ#p20:L5-L5].
5. **الحد الأقصى لحجم المرفق:** موجود لكن يُحال إلى الشاشة لا رقم ثابت [EG-ETA-PROPERTY-FAQ#p17:L8-L8].
