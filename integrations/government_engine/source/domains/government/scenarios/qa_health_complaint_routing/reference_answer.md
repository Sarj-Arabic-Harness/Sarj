# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

مركز الاتصال يشترط الجدية ونطاق القطاع والصفة، ويضيف التقرير أو رقم القومسيون بحسب الشكوى، لا لكل طلب بلا تمييز. مدته المعروضة22يوم و40دقيقة عمل وليست وعداً بالحكم. [QA-HEALTH-COMPLAINT#p1:L25-L48]
التحقيق مختلف: شكوى مكتوبة محددة الجهة ولا توازي جهة حكومية أخرى ولا مطالبات مالية، مع تعاون واحتمال إغلاق عند90يوماً دون تعاون أو عدم التزام بالفحص. النتيجة للمريض أو نائبه في حالتي القصر وفقد الأهلية؛ مستندات الطرف الثالث للجهات الرسمية المحددة. مدة177يوماً وساعتين تقدير خدمة، ولا تحول90يوم التعاون إلى مدة تحقيق. [QA-HEALTH-INVESTIGATION#p1:L25-L52]

```json
{
  "contact_center": {
    "published_days": 22,
    "published_extra_minutes": 40,
    "first_degree_representation_allowed": true,
    "documents": [
      "رقم البطاقة الصحية",
      "هوية قطرية",
      "جواز للزائر",
      "تقرير حديث إذا كانت طبية",
      "رقم القومسيون إن تعلقت بخدماته"
    ]
  },
  "professional_investigation": {
    "published_days": 177,
    "published_extra_hours": 2,
    "inactivity_closure_days": 90,
    "financial_compensation_in_scope": false,
    "concurrent_other_authority_case_allowed": false,
    "third_party_documents_publicly_shareable": false,
    "documents": [
      "نموذج شكوى مركز الاتصال",
      "هاتف وبريد المشتكي أو المريض",
      "هوية قطرية للمشتكي والمريض",
      "إضافات اختيارية من صور ومستندات"
    ]
  },
  "decision_rules": [
    "مركز الاتصال: نطاق صحي وجدية وبيانات؛ النيابة عن الغير للقرابة الأولى فقط بحسب البطاقة",
    "التحقيق: مكتوبة وذات طبيعة صحية/طبية وتحديد جهة الشكوى، مع شرط قابلية التحقيق في واقعة قديمة بتقدير المختص",
    "إذا كانت معروضة على جهة أمنية/قضائية أو حكومية أخرى قبل التحقيق أو أثناءه لا تتجاهل مانع التوازي",
    "التعويض المالي واسترداد العلاج خارج نطاق التحقيق؛ لا أحول ذلك إلى وعد بالحصول عليه من مسار بديل غير موثق",
    "التعاون والالتزام بمواعيد الخبراء؛ قد تغلق بعد90يوماً دون تعاون وليس تلقائياً عند كل تأخير",
    "نتائج التحقيق للمريض أو نائبه عند القصر/فقد الأهلية؛ مستندات الغير تشارك مع الجهات الرسمية الأمنية/القضائية لا تلقائياً مع كل قريب"
  ],
  "nodes": [
    {
      "id": "scope",
      "actor": "معد الحزمة",
      "action": "تحديد موضوع الشكوى وصفة الممثل دون افتراضها",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "screen",
      "actor": "معد الحزمة",
      "action": "فحص الاختصاص والتمثيل والتوازي والتعويض",
      "requires": [
        "scope"
      ],
      "status": "planned"
    },
    {
      "id": "docs",
      "actor": "صاحب الشكوى",
      "action": "جمع الأدلة الأساسية والمشروطة للمسار المناسب",
      "requires": [
        "screen"
      ],
      "status": "planned"
    },
    {
      "id": "cooperate",
      "actor": "المشتكي والإدارة",
      "action": "تقديم مكتوب عند التحقيق والرد وحضور الخبراء",
      "requires": [
        "docs"
      ],
      "status": "planned"
    },
    {
      "id": "release",
      "actor": "الإدارة",
      "action": "تسليم النتيجة للمستحق مع حماية مستندات الغير",
      "requires": [
        "cooperate"
      ],
      "status": "planned"
    }
  ],
  "unknown_inputs": {
    "complaint_subject": null,
    "relationship": null,
    "patient_capacity": null,
    "other_authority_proceeding": null,
    "medical_report": null
  }
}
```
