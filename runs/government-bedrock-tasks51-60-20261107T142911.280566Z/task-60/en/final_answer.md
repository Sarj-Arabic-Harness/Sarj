الحفظ مؤكَّد. إليك الملخص الكامل:

---

## ✅ الملفات المحفوظة — المسارات المحلية

| الملف | المسار | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-1/result.json` | 7,790 بايت |
| `review.md` | `bundle/revision-1/review.md` | 11,310 بايت |

---

## شرح ما احتوى عليه كل ملف وكيف استُند إليه

---

### `result.json` — بنية البيانات المنظَّمة

#### `filing_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `tax_registration_number_mandatory` | `false` | الخدمة للمسجَّل وغير المسجَّل [EG-ETA-PROPERTY-FAQ#p6:L7-L8] |
| `cancel_after_submission` | `false` | «لا يمكن إلغاء الطلب بعد تقديمه» [EG-ETA-PROPERTY-FAQ#p14:L7-L8] |
| `replace_attachment_after_submission` | `false` | «نعم، قبل تقديم عملية البيع فقط» [EG-ETA-PROPERTY-FAQ#p18:L4-L5] |
| `contract_format` | `"PDF"` | «تُرفع بصيغة PDF فقط» [EG-ETA-PROPERTY-FAQ#p16:L10-L10] |

#### `tax_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `stated_percent` | `2.5` | «بواقع 2.5% من إجمالي مبلغ البيع» [EG-ETA-PROPERTY-FAQ#p19:L4-L5] |
| `final_before_audit` | `false` | «تتحدد قيمة الضريبة النهائية وفقاً لنتيجة الفحص» [EG-ETA-PROPERTY-FAQ#p19:L9-L11] |

#### `payment_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `partial_payment_allowed` | `true` | «يمكن سداد الضريبة جزئياً» [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |
| `penalty_after_full_principal` | `true` | «بعد سداد المطالبة الأساسية كلياً» [EG-ETA-PROPERTY-FAQ#p22:L11-L12] |
| `retry_immediately_after_debit` | `false` | «لا تكرر عملية الدفع فوراً» [EG-ETA-PROPERTY-FAQ#p23:L4-L5] |

#### `clearance_rules`
| الحقل | القيمة | المستند |
|---|---|---|
| `payment_alone_sufficient` | `false` | الشروط الأربعة مجتمعة [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |
| `incorrect_certificate_usable` | `false` | «لا تعتمد عليها في الاستخدام الرسمي» [EG-ETA-PROPERTY-FAQ#p27:L4-L5] |
| `verification_identifiers` | `["clearance_number","seller_national_id","buyer_national_id"]` | [EG-ETA-PROPERTY-FAQ#p26:L4-L5] |

#### `nodes` — 18 عقدة مخطَّطة تغطي:
- **N01–N02:** إنشاء الحساب وتسجيل الدخول [EG-ETA-PROPERTY-FAQ#p8:L4-L6]
- **N03–N06:** إدخال البيانات ورفع المرفقات وإرسال الطلب ← **نقطة عدم الرجوع** [EG-ETA-PROPERTY-FAQ#p14:L9-L10]
- **N07–N10:** الاحتساب والفحص والفروق والاعتراض [EG-ETA-PROPERTY-FAQ#p19:L4-L11]
- **N11–N14:** السداد + مسار التعافي من الخصم بدون تحديث [EG-ETA-PROPERTY-FAQ#p23:L3-L11]
- **N15–N18:** شروط المخالصة + التحقق + مسار الشهادة الخاطئة [EG-ETA-PROPERTY-FAQ#p25:L8-L9], [EG-ETA-PROPERTY-FAQ#p27:L4-L5]

#### `unknown_inputs` — 7 حقول بقيم `null`
جميعها غير متاحة لأنه لا توجد معاملة منفَّذة ولا مدخلات خاصة بعملية بيع محددة.

---

### `review.md` — وثيقة المراجعة
تضمَّنت:
- **الوثيقة المرجعية والبوابات** (الرقم المختصر 16395، المنصة، التطبيق)
- **ملاحظة اختلاف تسمية الإصدار:** الغلاف يقول «أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] بينما الصفحة الأخيرة تقول «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]
- **الحدود الجغرافية:** المرحلة الحالية تشمل القاهرة والجيزة والقليوبية والإسكندرية فقط [EG-ETA-PROPERTY-FAQ#p5:L12-L12]
- **نقاط عدم الرجوع الثلاث:** الإرسال، تعديل القيمة، استبدال المرفق
- **مسارات التعافي الأربعة:** الخصم بدون تحديث، اختلاف القيمة/الفحص، الشهادة الخاطئة، فشل الرفع
- **جدول موحَّد** لجميع القواعد مع مراجع الصفحات والأسطر
