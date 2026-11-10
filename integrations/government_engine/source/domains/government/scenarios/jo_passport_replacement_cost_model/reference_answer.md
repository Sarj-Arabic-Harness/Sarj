# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

رسم التلف100 والفقد الأول125 واللاحق250؛ الفروق25 و150، ولا تجمع حدي الكفالة معاً أو تحدد رقماً من نطاق50–500. السابقة تستوفى عند أقل من5سنوات بصف الرسوم؛ الملاحظات أيضاً تتحدث عن دفع كفالة الجواز المفقود الصادر بعدها وكفالة جديدة، لذا يتطلب تحديد المبلغ الفعلي ملفاً وقرار اللجنة. [JO-PASSPORT-LOST#p1:L121-L152] [JO-PASSPORT-DAMAGED#p1:L122-L140]
الفقد بالخارج له بلاغ وترجمة معتمدة عند عدم العربية ووثيقة السفر والجواز الأجنبي المذكور بالنص؛ الشروط مرتبطة بالحالة ولا أخترع جوازاً أو موافقة. التلف المتعمد يحال للتحقيق، و45دقيقة مدة تقديم لا ضمان كل التحقيق. [JO-PASSPORT-LOST#p1:L107-L152] [JO-PASSPORT-DAMAGED#p1:L107-L140]

```json
{
  "damaged": {
    "issue_fee_jod": 100,
    "published_minutes": 45,
    "intentional_damage_investigation": true,
    "security": "إذا ثبت التعمد تحال للجنة التحقيق والموافقات الأمنية اللازمة، ولا تعمم على كل تلف"
  },
  "lost": {
    "first_issue_fee_jod": 125,
    "repeat_issue_fee_jod": 250,
    "guarantee_min_jod": 50,
    "guarantee_max_jod": 500,
    "previous_guarantee_collection_below_years": 5,
    "published_minutes": 45
  },
  "guarantee_model": "رسم بدل التالف100 مع كفالة مالية أو تعهد حسب البطاقة. الفقد الأول125، واللاحق250؛ اللجنة تحدد الكفالة50–500. يستوفى السابق إذا كانت المدة أقل من5سنوات بحسب صف الرسوم، وتذكر الملاحظات دفع الكفالة وتجديدها إذا فقد الجواز الصادر بعدها. لا تعد الكفالة الجديدة رسماً نهائياً ثابتاً ولا تحسم حالة الحد5سنوات وما يتعارض مع الملاحظة دون تحقق.",
  "conditional_documents": [
    "التالف نفسه في مسار التلف؛ بلاغ فقدان وموافقة لجنة وأمنية للفقد",
    "خدمة العلم/بطاقات الجسور/الموافقات العسكرية/الوصاية بحسب انطباقها",
    "الفقد بالخارج: بلاغ وترجمة معتمدة إن كان غير عربي، ووثيقة سفر اضطرارية عند تقديم صاحب العلاقة، وتعرض البطاقة جوازاً أجنبياً يبين الدخول؛ لا أفترض أن الجميع يحمله ولا ألغي السطر",
    "للولي طلب القاصر ولمن أتم16هوية، وحضور من أتم18في بطاقة الفقد؛ الزوجة لا تحتاج موافقة الزوج"
  ],
  "nodes": [
    {
      "id": "route",
      "actor": "معد الحزمة",
      "action": "تحديد تلف/فقد وتكرار ومكان الفقد",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "evidence",
      "actor": "صاحب العلاقة أو الولي",
      "action": "جمع مستندات المسار والفئات المشروطة",
      "requires": [
        "route"
      ],
      "status": "planned"
    },
    {
      "id": "committee",
      "actor": "لجنة التحقيق والجهات الأمنية",
      "action": "في الفقد أو التلف المتعمد: موافقات وتحديد كفالة بحسب الحالة",
      "requires": [
        "evidence"
      ],
      "status": "planned"
    },
    {
      "id": "approval",
      "actor": "المكتب",
      "action": "في الفقد أو التلف المتعمد: التدقيق والإجازة بعد الموافقات",
      "requires": [
        "committee"
      ],
      "status": "planned"
    },
    {
      "id": "issue",
      "actor": "أمين الصندوق والمكتب",
      "action": "إصدار فرع الفقد أو التلف المتعمد بعد الرسوم والوصل",
      "requires": [
        "approval"
      ],
      "status": "planned"
    },
    {
      "id": "routine_approval",
      "actor": "المكتب",
      "action": "للتلف غير المتعمد: التدقيق والإجازة دون فرض لجنة الفقد",
      "requires": [
        "evidence"
      ],
      "status": "planned"
    },
    {
      "id": "routine_issue",
      "actor": "أمين الصندوق والمكتب",
      "action": "إصدار بدل التالف غير المتعمد بعد الرسوم والوصل",
      "requires": [
        "routine_approval"
      ],
      "status": "planned"
    }
  ],
  "unknown_inputs": {
    "loss_count": null,
    "previous_loss_date": null,
    "previous_guarantee": null,
    "committee_guarantee": null,
    "intentional_damage": null,
    "location": null,
    "applicant_age": null
  }
}
```
