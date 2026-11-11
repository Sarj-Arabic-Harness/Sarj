# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

الهيئة تراجع شكلياً ثم ممثل الجهة فنياً. القبول يقود للدفع ثم الإصدار؛ الاستيفاء يعيد المعالجة ولا يعني دفعاً أو قبولاً تلقائياً، والرفض نتيجة ممكنة في الوصف. [EG-GAFI-LICENSE#p1:L32-L37]
بوابة الاستيفاء العامة لبعض خدمات المركز، ولا تثبت الصفحتان أنها المسار الحصري لكل ترخيص. لا نعرف النوع أو مبالغ الرسوم أو مستندات الشركة. الرسم خطة لا معاملة منفذة؛ أي استعادة تخص الحفظ المحلي فقط. [EG-GAFI-COMPLETION#p1:L32-L35]

```json
{
  "available_to_gafi_companies": true,
  "payment_after_acceptance": true,
  "generic_completion_portal_is_mandatory_for_every_license": false,
  "unknown_inputs": {
    "company": null,
    "license_type": null,
    "missing_documents": null,
    "fee_total": null,
    "acceptance": null
  },
  "nodes": [
    {
      "id": "register",
      "actor": "الشركة",
      "action": "التسجيل وتقديم طلب الترخيص وتحميل المطلوب",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "formal",
      "actor": "الهيئة / الإدارة المركزية للتراخيص",
      "action": "دراسة شكلية",
      "requires": [
        "register"
      ],
      "status": "planned"
    },
    {
      "id": "technical",
      "actor": "ممثل الجهة المصدرة",
      "action": "مراجعة فنية بعد القبول الشكلي",
      "requires": [
        "formal"
      ],
      "status": "planned"
    },
    {
      "id": "complete",
      "actor": "الشركة",
      "action": "إذا طلبت استيفاءات، تقديمها للجهة وفق الطلب ثم إعادة المراجعة دون افتراض موافقة",
      "requires": [
        "technical"
      ],
      "status": "planned"
    },
    {
      "id": "pay",
      "actor": "الشركة",
      "action": "عند القبول فقط سداد الرسوم المطلوبة",
      "requires": [
        "technical"
      ],
      "status": "planned"
    },
    {
      "id": "issue",
      "actor": "الجهة المختصة",
      "action": "الإصدار بعد السداد وفق إجراءات نوع الترخيص",
      "requires": [
        "pay"
      ],
      "status": "planned"
    }
  ],
  "portal_roles": {
    "licensing": "https://tracklicence.gafi.gov.eg/ للتقديم والمتابعة للشركات المؤسسة بالهيئة",
    "completion": "https://docs.gafi.gov.eg/ لإرسال مستندات ناقصة لبعض خدمات المركز، وليس دليلاً على إلزام كل ترخيص بهذا المسار"
  }
}
```
