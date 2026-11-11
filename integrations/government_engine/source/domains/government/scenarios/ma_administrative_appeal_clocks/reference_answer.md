# Authored reference — not an API answer

Private example, not a citation whitelist or independent human review. Alternative correct wording, graph order and sufficient observed evidence are accepted.

## Stage 1

### appeal.json

```json
{
  "scope": "historical_non_silence_approval_branch",
  "clocks": {
    "initial_appeal_days": 30,
    "president_response_days": 15,
    "invited_resolution_days": 10
  },
  "anchors": {
    "initial_appeal": "انقضاء أجل تسليم القرار عند السكوت أو تلقي الرد السلبي",
    "president_response": "الطعن لدى الرئيس وفق تسلسل النص؛ لا تاريخ تقويمي مقدم",
    "invited_resolution": "تاريخ التوصل بطلب الطعن كما يورده النص في مرحلة دعوة الرئيس"
  },
  "nodes": [
    {
      "id": "classify",
      "actor": "المرتفق والجهة المختصة",
      "action": "تحديد أن القرار ليس من مسار السكوت بمثابة موافقة وفحص النصوص اللازمة",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "initial",
      "actor": "المرتفق",
      "action": "طعن لدى رئيس الجماعة أو المجموعة أو الهيئة خلال الأجل من مرساته الصحيحة",
      "requires": [
        "classify"
      ],
      "status": "planned"
    },
    {
      "id": "no_response",
      "actor": "المرتفق",
      "action": "تحقق من عدم رد الرئيس في أقصى15 يوماً",
      "requires": [
        "initial"
      ],
      "status": "planned"
    },
    {
      "id": "escalate",
      "actor": "المرتفق",
      "action": "إحالة الأمر إلى الوالي أو العامل",
      "requires": [
        "no_response"
      ],
      "status": "planned"
    },
    {
      "id": "invite",
      "actor": "الوالي أو العامل",
      "action": "مراسلة الرئيس لدعوته للبت خلال10 أيام من التوصل وفق النص",
      "requires": [
        "escalate"
      ],
      "status": "planned"
    }
  ],
  "unknown_dates": {
    "negative_reply": null,
    "original_deadline": null,
    "appeal_received": null,
    "invitation_received": null
  },
  "operational_status": "لا تثبت الدورية التاريخية وحدها وضع النص التنظيمي المشار إليه أو النفاذ الحالي",
  "forbidden_inferences": [
    "السكوت ليس موافقة لكل قرار",
    "30+15+10 لا يثبت تاريخاً تقويمياً نهائياً ولا تعويضاً",
    "القائمة الإدارية ليست قائمة آلية لقرارات السكوت موافقة"
  ]
}

```

### review.md

```markdown
# طعن إداري وفق الدورية التاريخية
المسار هنا للقرارات التي لا يمكن اعتبار السكوت فيها موافقة: الطعن خلال30 يوماً من انقضاء أجل تسليم القرار عند السكوت أو من تلقي الرد السلبي، لدى رئيس الجماعة أو المجموعة أو الهيئة المختصة. لا نستبدل التاريخين بتاريخ إيداع الملف الأصلي. [MA-SRC-CIRCULAR-D2794#p2:L10-L13]
إذا لم يرد الرئيس في أجل أقصاه15 يوماً تجوز الإحالة إلى الوالي أو العامل، الذي يراسل الرئيس للبت خلال10 أيام من التوصل بطلب الطعن وفق صياغة الدورية؛ لا يصدر الوالي القرار الإداري نفسه بمجرد الإحالة. لا تُضغط هذه المراحل إلى مهلة كلية مضمونة55 يوماً. [MA-SRC-CIRCULAR-D2794#p2:L11-L13]
تذكر الدورية شروط تشغيل مرتبطة بصدور النص التنظيمي للمادة19. لذلك نبني منطقاً تاريخياً لا نثبت تشغيله اليوم ولا نصنف معاملة خاصة دون نصها ووقائعها. سقفا30/60 يوماً لمعالجة الطلب في الصفحة الأولى ليسا أجل الطعن نفسه. [MA-SRC-CIRCULAR-D2794#p3:L18-L20] [MA-SRC-CIRCULAR-D2794#p1:L1-L24]
كل التواريخ مجهولة، والرسم مخطط لا إيداع طعن حقيقي ولا قرار صامت بمنح حق. لم نختلق رداً سلبياً أو تاريخ استلام.

```
