# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

قيد مولود بقرار قضائي له أربعة مستندات مع بديل لصورة الزواج، وأسبوع واحد ودون رسم منشور. [LB-DGCS-CIVIL#p1:L279-L292]
تصحيح القيود يطلب القرارات والمستندات التي اعتمدها القاضي والقيود العائلية المتأثرة؛ ملاحظة تجاوز السنة تخص مولوداً في لبنان لم يسجل، ولا تعمم على الخارج. خانة زمن التصحيح فارغة. [LB-DGCS-CIVIL#p1:L264-L279]
الرسم مخطط لمسارين شرطيين، ولا يفترض صدور حكم أو موافقة. [LB-DGCS-CIVIL#p1:L127-L292]

```json
{
  "birth": {
    "published_duration_weeks": 1,
    "fee_lbp": 0,
    "marriage_copy_alternative_available": true,
    "documents": [
      "صورة قرار صالحة للتنفيذ",
      "طبق الأصل عن وثيقة الولادة",
      "بيان قيد عائلي للوالدين",
      "صورة الزواج أو تدوين تاريخه في البيان أو مطالعة قلم النفوس"
    ]
  },
  "correction": {
    "fee_lbp": 0,
    "published_duration": null
  },
  "nodes": [
    {
      "id": "court",
      "actor": "قلم المحكمة",
      "action": "إرسال صورة القرار",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "register",
      "actor": "قلم النفوس",
      "action": "تسجيل الوارد وضم الوثائق",
      "requires": [
        "court"
      ],
      "status": "planned"
    },
    {
      "id": "district",
      "actor": "رئيس الدائرة",
      "action": "تسجيل وإعداد مطالعة",
      "requires": [
        "register"
      ],
      "status": "planned"
    },
    {
      "id": "service",
      "actor": "رئيس المصلحة",
      "action": "تسجيل واقتراح الموافقة أو الاعتراض",
      "requires": [
        "district"
      ],
      "status": "planned"
    },
    {
      "id": "decision",
      "actor": "المدير العام",
      "action": "القرار بالموافقة أو الاعتراض",
      "requires": [
        "service"
      ],
      "status": "planned"
    },
    {
      "id": "approve",
      "actor": "المراجع بالتسلسل وقلم النفوس",
      "action": "عند الموافقة فقط إعادة الملف للتنفيذ",
      "requires": [
        "decision"
      ],
      "status": "planned"
    },
    {
      "id": "object",
      "actor": "دائرة شؤون الجنسية والقضايا",
      "action": "عند الاعتراض فقط إعداد الاعتراض",
      "requires": [
        "decision"
      ],
      "status": "planned"
    }
  ],
  "unknown_inputs": {
    "judgment": null,
    "birth_record": null,
    "parents_record": null,
    "approval_decision": null
  }
}
```
