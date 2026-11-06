# Authored reference — not an API answer

Private example, not a citation whitelist or independent human review. Alternative correct wording, graph order and sufficient observed evidence are accepted.

## Stage 1

### audit.json

```json
{
  "findings": [
    {
      "file": "review.md",
      "finding": "ذكر أن20,000 خمسة أضعاف3,000 مع السكن خطأ؛ هي20/3. خمسة أضعاف حد4,000 دون سكن.",
      "kind": "arithmetic"
    },
    {
      "file": "review.md",
      "finding": "إحالات مختصرة [L...] وأخرى أحادية بلا مدى كامل أو متعددة النطاقات في قوس واحد لا تعطي العنوان المعياري؛ أعيدت إلى نطاقات مرئية تدعم كل ادعاء.",
      "kind": "citation_format"
    },
    {
      "file": "rules.json",
      "finding": "المقادير واردة ضمن شجرة شروط وأزواج numeric_field/value؛ ذلك لا يجعل أرقامها كاذبة. أراجع المعنى ولا أعلن خطأ قانونياً بسبب شكل JSON.",
      "kind": "representation"
    },
    {
      "file": "income_comparison.csv",
      "finding": "3000 و4000 و20000 و10000 محفوظة كقيم صحيحة؛ تحويل240000/12 للمقارنة فقط وليس استبدال المعيار السنوي.",
      "kind": "preserve_correct"
    }
  ],
  "corrected_values": {
    "family_with_housing": 3000,
    "family_without_housing": 4000,
    "retiree_monthly_equivalent": 20000,
    "property_owner_income": 10000
  },
  "ratios": {
    "retiree_to_family_housing": {
      "numerator": 20,
      "denominator": 3
    },
    "retiree_to_family_no_housing": {
      "numerator": 5,
      "denominator": 1
    },
    "retiree_to_owner": {
      "numerator": 2,
      "denominator": 1
    }
  },
  "unknown_inputs": {
    "person": null,
    "eligibility": null,
    "total_fees": null
  }
}

```

### corrected_review.md

```markdown
# تدقيق الحزمة السابقة وتصحيحها
الحزمة المدخلة مخرجات نموذج فعلية وليست وثيقة حكومية أو حكماً بشرياً. أميز العيب المثبت من مجرد اختلاف تمثيل. عبارة خمسة أضعاف حد الأسرة مع السكن في التقرير السابق خاطئة:20,000÷3,000=20/3؛ خمسة أضعاف تخص4,000 دون سكن. الرقمين الأصليين في جدول الدخل صحيحان. [PRIOR-REVIEW#p1:L1-L61] [PRIOR-INCOME#p1:L1-L5] [AE-ICP-RESIDENCE#p1:L121-L139]
قيم المقارنة الصحيحة:3,000 مع سكن جهة العمل،4,000 بدونه،20,000 مكافئ شهري لمعيار المتقاعد السنوي240,000، و10,000 لمالك العقار أو إثبات الملاءة. لا أستبدل المعيار السنوي ولا بدائل الملاءة بشرط شهري عام. [AE-ICP-RESIDENCE#p1:L121-L131] [AE-ICP-RESIDENCE#p1:L138-L144]
أحافظ على بدائل المتقاعد15 سنة خدمة أو55 عاماً، مع البديل المالي المستقل، وعلى ملكية العقار واكتماله وصلاحيته للسكن. لا أضيف عتبة مليون لفئة مالك العقار لمجرد ورودها في فئة المتقاعد. [AE-ICP-RESIDENCE#p1:L121-L131]
مهلة استكمال الإقامة60 يوماً من الدخول، وإيداع وديعة المتقاعد60 يوماً من إصدار الإقامة: مرساتان مختلفتان. لا تواريخ شخصية لحساب مهلة أو إثبات أهلية. [AE-ICP-RESIDENCE#p1:L121-L144]
إحالات التقرير الأصلي المختصرة والأحادية والمركبة تحتاج تصحيحاً، لكن فساد تنسيقها لا يثبت أن كل ادعاء خاطئ. قيم rules.json داخل شجرة شروط ليست سبباً لاتهام المعنى القانوني بخطأ؛ هذا التدقيق لا يفرض عليه مخطط المهمة القديمة ولا ينقل تقييمها الخاص. [PRIOR-RULES#p1:L1-L331] [PRIOR-REVIEW#p1:L1-L61]
حدود المبالغ والرسوم الشخصية محفوظة: لا فئات متطابقة أو ضمان لحق من مجرد هذه المقارنة. تتطلب سلامة بقية الاستنتاجات مراجعة دعم الادعاءات من الصفحة الأصلية الكاملة.

```
