# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

التسجيل الجديد للأجنبي ببيروت يحتاج المختار والشاهدين والطبيب عند وجوده والجواز أو بديله للسوري/قيد الدرس وإفادة السفارة؛ خارج بيروت تحال لجهة المحافظة. النسخة من الخارج لها قناة دبلوماسية ووثيقة أو تاريخ وفاة. [LB-DGCS-FOREIGN#p1:L29-L47]
الأرشيف ليس إعادة تسجيل ولا حلاً تلقائياً لكل طلب من الخارج: الطلب مصدق ومحال، والهوية القديمة و/أو هوية الأم و/أو الأخ بدائل عند تعذر الرقم والتاريخ.15دقيقة مشروطة بوجود الرقم وتاريخ التنفيذ، ولا مهلة رقمية منشورة عند غيابهما. طابع100ألف للطلب و100ألف للنسخة يعطى200ألف لهذا النطاق فقط. [LB-DGCS-ARCHIVE#p1:L29-L39]
لا أخلط طوابع الأرشيف بأرقام صفحة الوفاة القديمة أو أزعم أنها تلغيها. كل رقم محصور بنصه مع تحقق النفاذ قبل إجراء فعلي. [LB-DGCS-FOREIGN#p1:L39-L46] [LB-DGCS-ARCHIVE#p1:L33-L39]

```json
{
  "registration": {
    "beirut_published_days": 1,
    "delay_threshold_days": 45,
    "syrian_or_understudy_passport_substitution": true,
    "documents": [
      "وفاة منظمة ومصدقة من المختار وشاهدان وطبيب فاحص عند وجوده",
      "جواز المتوفى أو مطابقة القيد للسوري/قيد الدرس",
      "إفادة سفارة بالقيود والوضع العائلي"
    ],
    "geography": "خارج بيروت: قلم أو قسم النفوس بالمحافظة؛ قيد الدرس له مطابقة للأمن العام، وتنقل النسخ عبر الجهات المذكورة بحسب الحالة"
  },
  "abroad_copy": {
    "route": "السفارة اللبنانية في بلد الإقامة أو البعثة الدبلوماسية لبلده في لبنان",
    "evidence": "صورة الوثيقة أو على الأقل تاريخ الوفاة بالتفصيل"
  },
  "archive_copy": {
    "application_stamp_lbp": 100000,
    "document_stamp_lbp": 100000,
    "one_request_one_copy_stamp_total_lbp": 200000,
    "with_number_and_date_minutes": 15,
    "without_number_and_date_minutes": null,
    "fallback": "هوية قديمة للمعني و/أو الأم و/أو أحد الإخوة إذا تعذر رقم وتاريخ الوثيقة",
    "submission": "طلب من صاحب العلاقة مصدق من المختار ومحال من مأمور النفوس؛ بالبريد الرسمي أو بيد صاحبه أو وكيله القانوني، والبريد يعاد إلى مرجعه"
  },
  "fee_scope": "200000ل.ل مجموع طابعي طلب أرشيف واحد ونسخة واحدة وفق صفحته، لا رسم تسجيل الوفاة ولا سعر شامل. صفحة الأجانب تعرض1000ل.ل لكل مستند وغرامات قديمة مرتبطة29/12/1997 و45يوماً؛ أوردها منسوبة للنص ولا أثبت نفاذها اليوم أو أن صفحة الأرشيف تعدلها.",
  "nodes": [
    {
      "id": "scope",
      "actor": "صاحب الطلب",
      "action": "تحديد تسجيل جديد أم نسخة منفذة ومكان الطلب",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "register",
      "actor": "قلم/دائرة النفوس المختصة",
      "action": "لتسجيل جديد: المستندات والمطابقة والتحويل بحسب المكان والجنسية",
      "requires": [
        "scope"
      ],
      "status": "planned"
    },
    {
      "id": "foreign_copy",
      "actor": "السفارة أو البعثة المذكورة",
      "action": "للنسخة من الخارج: صورة الوثيقة أو تاريخ الوفاة",
      "requires": [
        "scope"
      ],
      "status": "planned"
    },
    {
      "id": "archive",
      "actor": "مأمور النفوس ودائرة الإحصاء",
      "action": "للأرشيف: الطلب المصدق ومعلومات الوثيقة أو بدائل الهوية",
      "requires": [
        "scope"
      ],
      "status": "planned"
    },
    {
      "id": "deliver",
      "actor": "الدائرة المختصة",
      "action": "تسليم النسخة لصاحبها/وكيله أو إعادتها بالبريد الرسمي لمرجعها",
      "requires": [
        "archive"
      ],
      "status": "planned"
    }
  ],
  "unknown_inputs": {
    "nationality": null,
    "event_place": null,
    "event_date": null,
    "document_number": null,
    "execution_date": null,
    "applicant_authority": null
  }
}
```
