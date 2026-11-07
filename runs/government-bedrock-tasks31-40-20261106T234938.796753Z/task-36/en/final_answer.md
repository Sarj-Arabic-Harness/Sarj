الحزمة محفوظة بنجاح في **revision-2**. فيما يلي ملخص ما تغيّر وما يحتوي عليه كل ملف:

---

## المسارات المحلية

| الملف | المسار |
|-------|--------|
| `replacement.json` | `bundle/revision-2/replacement.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر من revision-1 إلى revision-2

### في `replacement.json`

| الحقل | revision-1 (تالف) | revision-2 (فاقد) | المصدر |
|-------|------|------|--------|
| `scope` | `"damaged"` | `"lost"` | — |
| `service_fee_jod` | 5 | 5 | [JO-CSPD-CARD-LOST#p1:L135-L135] |
| `undertaking_face_value_jod` | `null` | **10** | [JO-CSPD-CARD-LOST#p1:L117-L117] |
| `stamp_jod` | `null` | **1** | [JO-CSPD-CARD-LOST#p1:L117-L117] |
| `undertaking_years` | `null` | **3** | [JO-CSPD-CARD-LOST#p1:L134-L134] |
| الوثائق المطلوبة | 3 بنود (تشمل البطاقة التالفة) | **4 بنود** (حُذفت البطاقة التالفة، أُضيف التعهد المالي وبلاغ الفقدان) | [JO-CSPD-CARD-LOST#p1:L115-L118] |

### الثوابت التي لم تتغيّر
- **`unknown_inputs`** كما هي: `age`, `nationality`, `card_issue_date`, `undertaking_due` جميعها `null` — لأن الوثيقة لا تُفصح عن قيمها ولم تُقدَّم من المستخدم.
- **تسلسل الإجراءات:** 7 خطوات متطابقة في الترتيب [JO-CSPD-CARD-LOST#p1:L120-L126].
- **الزمن:** 45 دقيقة [JO-CSPD-CARD-LOST#p1:L127-L127].

### نقطة جوهرية على `undertaking_due`
الكفالة تستحق خلال 3 سنوات من تاريخ إصدار البطاقة **الفاقدة** [JO-CSPD-CARD-LOST#p1:L134-L134]، لكن `card_issue_date` مجهول، فيبقى `undertaking_due` مجهولاً بالتبعية، والرسوم عند الطلب تُحتسب «حسب قيمة التعهد إذا كان مستحقاً» [JO-CSPD-CARD-LOST#p1:L136-L136] — أي أن دفع الـ 10 دنانير مشروط بحالة الاستحقاق غير المعروفة.
