تم الحفظ بنجاح. إليك ملخص المراجعة الكاملة:

---

## ✅ تأكيد الحفظ — المراجعة 2

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `guide.md` | `bundle/revision-2/guide.md` | 21,621 بايت |
| `result.json` | `bundle/revision-2/result.json` | 1,461 بايت |

---

## ما الذي تغيّر وما الذي ثبت

### ✦ تغييرات التوجيه (scope: vat_group → top_up_tax)

**التركيز الجديد — مقدِّم الطلب والحساب:**
- **من يُقدِّم:** عند تعيين كيان مبلغ معين محلي، هو **وحده** يجوز له التقديم نيابةً عن أي كيان أو منشأة دائمة في المجموعة. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]
- **بأي حساب:** حساب إمارات تاكس **ورقم تسجيل الضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي تحديدًا، لا أي حساب آخر. [AE-PRIVATE-CLARIFICATIONS#p13:L15-L17]

**حد جوهري جديد — نطاق المسائل المقبولة:**
الحد الأدنى للضريبة التكميلية المحلية المؤهلة خارج النطاق **بالكامل** في الإصدار الحالي، باستثناء استفسارات التسجيل وحدها. ستُعلن الهيئة عن تاريخ قبول سائر المسائل في الربع الرابع من 2026. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]

**تحديث result.json:**
- `scope` → `"top_up_tax"`
- `designated_entity_rule` و`designated_entity_account` مضافتان في `_citations`

### ✦ ما ثبت بلا تغيير

جميع القيم العددية والمعلوماتية الآتية محفوظة من المراجعة الأولى لأن أدلتها لم تتغير:

| الحقل | القيمة | السند |
|---|---|---|
| `single_tax_fee_aed` | 1500 | [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] |
| `multi_tax_fee_aed` | 2250 | [AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] |
| `partial_refund_aed` | 750 | [AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] |
| `draft_deadline_workdays` | 40 | [AE-PRIVATE-CLARIFICATIONS#p19:L8-L9] |
| `information_reply_workdays` | 40 | [AE-PRIVATE-CLARIFICATIONS#p14:L12-L13] |
| `response_workdays` | 60 | [AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] |
| `withdrawal_refund_window_workdays` | 2 | [AE-PRIVATE-CLARIFICATIONS#p19:L17-L19] |
| `upload_limit_mb` | 5 | [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] |
| `request_language_controls_answer` | true | [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] |
| `unknown_inputs` (جميع القيم) | null | لا دليل كافٍ لأي منها |
