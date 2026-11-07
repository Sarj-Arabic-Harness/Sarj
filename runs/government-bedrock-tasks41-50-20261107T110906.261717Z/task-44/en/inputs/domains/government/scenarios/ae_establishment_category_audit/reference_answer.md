# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

الربط بين الفئات ولوحات HTML يمنع نقل مستندات المرسوم إلى القطاع الخاص أو ضمان السياحة للجهات الحكومية. [AE-ICP-ESTABLISHMENT#p1:L304-L356]
رسوم الإصدار لكل سنة؛ الضمانات ليست غرامات ولا تكاليف نهائية بالضرورة. لا أحسب فاتورة بلا مدة وفئة وانطباق سياحي. تتطلب المنطقة الحرة التقديم عبر سلطتها، والهوية/الرقم الموحد شرط للمخول الخاص قبل البدء. [AE-ICP-ESTABLISHMENT#p1:L111-L147]

```json
{
  "categories": {
    "government": {
      "application_fee_aed": 100,
      "annual_issue_fee_aed": 100,
      "smart_fee_aed": 100,
      "system_subscription_aed": 2000,
      "requirements": [
        "هوية المخولين",
        "قرار أو مرسوم أو قانون الإنشاء",
        "مزودو الخدمة المعتمدون",
        "الاستيفاء عند الإرجاع"
      ],
      "documents": [
        "مرسوم التأسيس",
        "قرار مجلس الإدارة",
        "رسالة فتح ملف موقعة من الرئيس أو المفوض",
        "اعتماد التوقيع"
      ]
    },
    "private": {
      "application_fee_aed": 100,
      "annual_issue_fee_aed": 100,
      "smart_fee_aed": 100,
      "system_subscription_aed": 2000,
      "tourism_guarantee_aed": 75000,
      "system_guarantee_aed": 1000,
      "guarantee_deposit_fee_aed": 20,
      "requirements": [
        "رخصة تجارية سارية",
        "هوية أو رقم موحد ساري لأحد المخولين",
        "مزود معتمد",
        "سلطة المنطقة الحرة للشركات التابعة لها"
      ],
      "documents": [
        "الرخصة التجارية وتوضيح أصحاب العلاقة لذ.م.م",
        "اعتماد توقيع",
        "عقد التأسيس عند الشراكة",
        "متطلبات الحكومة المحلية حسب الإمارة"
      ]
    }
  },
  "penalties": {
    "noncompliance_aed": 2000,
    "inactive_establishment_visas_aed": 20000,
    "smart_services_misuse_aed": 2000
  },
  "unknown_inputs": {
    "applicant_category": null,
    "years": null,
    "tourism_status": null,
    "local_emirate_requirements": null,
    "payable_total": null
  }
}
```
