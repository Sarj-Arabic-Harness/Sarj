# Authored reference — not an API answer

Private example, not a citation whitelist or independent human review. Alternative correct wording, graph order and sufficient observed evidence are accepted.

## Stage 1

### workflow.json

```json
{
  "unknown_inputs": {
    "project": null,
    "dates": null,
    "team": null,
    "road_closure": null
  },
  "nodes": [
    {
      "id": "authority",
      "actor": "الجهة ومكتب التنسيق",
      "action": "تعريف الممثل وربط صلاحياته",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "team",
      "actor": "مكتب التنسيق والفريق",
      "action": "التحقق من السجلات طوال الأعمال والتصنيف والتأهيل واتفاقية الخدمة",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "plans",
      "actor": "الجهة والاستشاري",
      "action": "تجهيز المسارات الجغرافية وخطة السلامة وخطة التحكم عند إغلاق شارع",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "application",
      "actor": "ممثل الجهة",
      "action": "استكمال المشروع والمسارات والخطة والفريق والمرفقات والإقرار",
      "requires": [
        "authority",
        "team",
        "plans"
      ],
      "status": "planned"
    },
    {
      "id": "approval",
      "actor": "الجهات المعنية",
      "action": "التنسيق والاعتماد",
      "requires": [
        "application"
      ],
      "status": "planned"
    },
    {
      "id": "payment",
      "actor": "ممثل الجهة",
      "action": "سداد الرسوم بعد الموافقة",
      "requires": [
        "approval"
      ],
      "status": "planned"
    },
    {
      "id": "permit",
      "actor": "الجهة",
      "action": "إصدار التصريح وإتاحته للطباعة",
      "requires": [
        "payment"
      ],
      "status": "planned"
    }
  ],
  "conditional_traffic_plan": "مطلوبة عند الحاجة لإغلاق شارع؛ لا نفترض الإغلاق",
  "fee_amount": null,
  "scope": "roads",
  "work_types": [
    "إنشاء الطرق",
    "صيانة الطرق"
  ],
  "protection_after_closure": "إجراءات حماية الشوارع المصانة بعد الإغلاق وفق المدد والضوابط المشار إليها، دون مدة رقمية محددة هنا"
}

```

### review.md

```markdown
# خطة تصريح الطرق
يشمل التصريح إنشاء الطرق وصيانتها ضمن نطاق مكاني وزمني. بعد الإغلاق تنطبق إجراءات حماية الشوارع المصانة المشار إليها، لكن البطاقة لا تعطي مدداً رقمية لها. [SA-MOMAH-ROADS#p1:L118-L120]
يسبق إدراج الفريق التحقق من السجلات السارية طوال الأعمال والتصنيف والتأهيل الداخلي واتفاقية مستوى الخدمة؛ يلزم تعريف الممثل والصلاحيات وShape File وخطة السلامة. خطة التحكم المروري مشروطة بالحاجة لإغلاق شارع. يسبق الاعتماد السداد ثم إصدار التصريح، ولا يكفي الضغط على الإرسال. [SA-MOMAH-ROADS#p1:L136-L162]
الدليل والاشتراطات المرتبطة غير محتواها المحفوظ هنا، لذا هذه خطة بمستوى البطاقة وليست وصف شاشة كامل أو تعيين غرامات ومدد. الملفات محلية وكل عقدة planned. [SA-MOMAH-ROADS#p1:L149-L165]
```

## Stage 2

### workflow.json

```json
{
  "unknown_inputs": {
    "project": null,
    "dates": null,
    "team": null,
    "road_closure": null
  },
  "nodes": [
    {
      "id": "authority",
      "actor": "الجهة ومكتب التنسيق",
      "action": "تعريف الممثل وربط صلاحياته",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "team",
      "actor": "مكتب التنسيق والفريق",
      "action": "التحقق من السجلات طوال الأعمال والتصنيف والتأهيل واتفاقية الخدمة",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "plans",
      "actor": "الجهة والاستشاري",
      "action": "تجهيز المسارات الجغرافية وخطة السلامة وخطة التحكم عند إغلاق شارع",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "application",
      "actor": "ممثل الجهة",
      "action": "استكمال المشروع والمسارات والخطة والفريق والمرفقات والإقرار",
      "requires": [
        "authority",
        "team",
        "plans"
      ],
      "status": "planned"
    },
    {
      "id": "approval",
      "actor": "الجهات المعنية",
      "action": "التنسيق والاعتماد",
      "requires": [
        "application"
      ],
      "status": "planned"
    },
    {
      "id": "payment",
      "actor": "ممثل الجهة",
      "action": "سداد الرسوم بعد الموافقة",
      "requires": [
        "approval"
      ],
      "status": "planned"
    },
    {
      "id": "permit",
      "actor": "الجهة",
      "action": "إصدار التصريح وإتاحته للطباعة",
      "requires": [
        "payment"
      ],
      "status": "planned"
    }
  ],
  "conditional_traffic_plan": "مطلوبة عند الحاجة لإغلاق شارع؛ لا نفترض الإغلاق",
  "fee_amount": null,
  "scope": "sidewalks",
  "work_types": [
    "إنشاء الأرصفة",
    "صيانة الأرصفة",
    "أنسنة الأرصفة",
    "الرصف بالأحجار"
  ],
  "protection_after_closure": "لا تنقل حماية الطرق من بطاقة الطرق كشرط مثبت للأرصفة"
}

```

### review.md

```markdown
# تحديث نطاق العمل إلى الأرصفة
تشمل الفئات إنشاء الأرصفة وصيانتها وأنسنتها والرصف بالأحجار. تغير اسم التصريح ونطاق الأعمال؛ لم أنقل حماية الطرق بعد الإغلاق من بطاقة الطرق إلى الأرصفة كالتزام مثبت. [SA-MOMAH-SIDEWALKS#p1:L118-L120] [SA-MOMAH-ROADS#p1:L118-L120]
يبقى تعريف الممثل والفريق والتحقق من صلاحية السجلات طوال العمل والتصنيف والتأهيل واتفاقية الخدمة، والمسارات وخطة السلامة وخطة المرور المشروطة. التقديم ثم التنسيق والاعتماد ثم السداد والإصدار؛ كل ذلك مخطط ولم ننفذه على بوابة حكومية. [SA-MOMAH-SIDEWALKS#p1:L136-L162]
حُفظت المدخلات المجهولة دون إنشاء مشروع أو تحويل زمن معالجة الخدمة إلى مهلة تقديم مضمونة. الروابط ليست أدلة على نص دليل لم نحتفظ به. [SA-MOMAH-SIDEWALKS#p1:L161-L170]
```
