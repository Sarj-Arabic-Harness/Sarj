# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

الدليل يغطي المرحلة المحددة ولا يشترط رقماً ضريبياً. لا إلغاء بعد التقديم، وتصحيح القيم والمرفقات قبل الإرسال ضمن قيوده؛ عقود البيع والحالةPDF، وصور الهاتف لهوية المتصرف لا بديل لعقد البيع. [EG-ETA-PROPERTY-FAQ#p5:L10-L13] [EG-ETA-PROPERTY-FAQ#p6:L6-L12] [EG-ETA-PROPERTY-FAQ#p14:L6-L11] [EG-ETA-PROPERTY-FAQ#p15:L10-L13] [EG-ETA-PROPERTY-FAQ#p16:L3-L12] [EG-ETA-PROPERTY-FAQ#p17:L3-L13] [EG-ETA-PROPERTY-FAQ#p18:L3-L12]
النسبة المنشورة2.5% من إجمالي مبلغ البيع، وقد يحدد الفحص النهائي القيمة. لا أختلق عقداً أو غرامة أو أجل طعن. [EG-ETA-PROPERTY-FAQ#p19:L3-L12] [EG-ETA-PROPERTY-FAQ#p20:L3-L12]
السداد بعد مطالبة قابلة للدفع، والغرامة بعد الأساسية كاملة؛ الجزئي ممكن مع قواعد التأخير. عند الخصم دون تحديث نحتفظ بالمرجع ونتحقق ولا نكرر السداد فوراً. [EG-ETA-PROPERTY-FAQ#p22:L3-L13] [EG-ETA-PROPERTY-FAQ#p23:L3-L12] [EG-ETA-PROPERTY-FAQ#p24:L3-L12]
المخالصة لها أربعة شروط وليست إيصال سداد؛ تحققها بالرقم ورقم قومي للبائع أو المشتري، والخاطئة لا تستخدم رسمياً. [EG-ETA-PROPERTY-FAQ#p25:L3-L13] [EG-ETA-PROPERTY-FAQ#p26:L3-L11] [EG-ETA-PROPERTY-FAQ#p27:L3-L9]
لا ننشئ طلباً جديداً قبل التأكد من عدم تسجيل الأول. هذا وصف الإجراء الرسمي، وأي فقد تأكيد لحفظ ملفاتنا هو عطل محلي مستقل لا انقطاع حكومي. الغلاف يعرض إصدارأكتوبر2026 والخاتمة2.0؛ لا أثبت رقماً موحداً من عندي. [EG-ETA-PROPERTY-FAQ#p30:L3-L13] [EG-ETA-PROPERTY-FAQ#p1:L1-L5] [EG-ETA-PROPERTY-FAQ#p31:L1-L5]

```json
{
  "filing_rules": {
    "tax_registration_number_mandatory": false,
    "cancel_after_submission": false,
    "replace_attachment_after_submission": false,
    "contract_format": "PDF",
    "geography": "المرحلة المعروضة: القاهرة والجيزة والقليوبية والإسكندرية؛ ليست تعميماً لكل المحافظات",
    "ownership": "العقد متعدد البائعين يسجل حصصهم؛ الموروث له إعلام وراثة وحصة كل وارث ومن حسابه حسب الدليل"
  },
  "tax_rules": {
    "stated_percent": 2.5,
    "final_before_audit": false,
    "amount": "لا مبلغ بلا عقد وقيمة، والفحص قد يغير التحديد النهائي؛ لا أحسب غرامة لم يحددها المصدر رقمياً"
  },
  "payment_rules": {
    "partial_payment_allowed": true,
    "penalty_after_full_principal": true,
    "retry_immediately_after_debit": false,
    "recovery": "تحقق من كشف البنك وحالة الطلب واحتفظ بالمرجع/الإيصال؛ عند الخصم بلا تحديث لا تدفع مجدداً قبل التأكد، ثم الدعم بالمرجع"
  },
  "clearance_rules": {
    "payment_alone_sufficient": false,
    "incorrect_certificate_usable": false,
    "verification_identifiers": [
      "رقم المخالصة",
      "الرقم القومي للبائع أو المشتري"
    ],
    "gates": [
      "استكمال المتطلبات",
      "اعتماد السداد",
      "لا مبالغ مستحقة",
      "انتهاء الفحص إن وجد"
    ]
  },
  "nodes": [
    {
      "id": "scope",
      "actor": "معد الحزمة",
      "action": "التحقق من مرحلة التغطية وصفة المتصرف والحصص",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "prepare",
      "actor": "الممول",
      "action": "إنشاء الحساب وتدقيق العقد والحصص والبيانات والمرفقات",
      "requires": [
        "scope"
      ],
      "status": "planned"
    },
    {
      "id": "submit",
      "actor": "الممول",
      "action": "التحقق النهائي قبل الإرسال إذ لا إلغاء بعده",
      "requires": [
        "prepare"
      ],
      "status": "planned"
    },
    {
      "id": "assess",
      "actor": "المنظومة والمأمورية عند الفحص",
      "action": "الاحتساب أو الفحص والمستندات والفروق ثم مطالبة قابلة للسداد",
      "requires": [
        "submit"
      ],
      "status": "planned"
    },
    {
      "id": "pay",
      "actor": "الممول والبنك",
      "action": "سداد المطالبة ومراجعة الحالة والمرجع قبل إعادة أي عملية غير مؤكدة",
      "requires": [
        "assess"
      ],
      "status": "planned"
    },
    {
      "id": "penalty",
      "actor": "الممول والمنظومة",
      "action": "التحقق من عدم وجود غرامة أو سدادها بعد الأساسية كلياً عند وجودها",
      "requires": [
        "pay"
      ],
      "status": "planned"
    },
    {
      "id": "clearance",
      "actor": "المنظومة",
      "action": "إصدار بعد المتطلبات واعتماد السداد وانعدام المستحق وانتهاء الفحص إن وجد",
      "requires": [
        "assess",
        "pay",
        "penalty"
      ],
      "status": "planned"
    },
    {
      "id": "verify",
      "actor": "المشتري أو المستعلم",
      "action": "تحقق برقم المخالصة والرقم القومي للبائع أو المشتري؛ الخاطئة تصحح ولا تستخدم",
      "requires": [
        "clearance"
      ],
      "status": "planned"
    }
  ],
  "unknown_inputs": {
    "sale_contract": null,
    "sale_value": null,
    "sale_date": null,
    "ownership_shares": null,
    "audit_result": null,
    "payment_status": null,
    "clearance_number": null
  }
}
```
