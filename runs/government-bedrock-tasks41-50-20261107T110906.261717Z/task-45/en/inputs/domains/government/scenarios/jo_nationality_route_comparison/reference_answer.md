# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

المدد العامة إقامة15 سنة للمادة4 و4 سنوات للمادة12؛ الرسوم والـ500فلس منفصلة عن غرامة تأخير التسجيل المشروطة. يوم العمل لا يمثل كل رحلة التجنس. [JO-CSPD-NATIONALITY#p1:L106-L140]
للزوجات3 أو5سنوات زواج قائم وقانوني وموافقة الوزير والأمن، و250ديناراً و45دقيقة للخدمة المنشورة. عند طلاق سابق يعاد حساب المدة من الزواج الجديد. لا أجزم بالأهلية من مدة وحدها. [JO-CSPD-WIVES#p1:L106-L134]

```json
{
  "general": {
    "article4_residence_years": 15,
    "article12_residence_years": 4,
    "application_fee_jod": 100,
    "stamp_fils": 500,
    "arab_expatriate_certificate_jod": 3000,
    "foreign_certificate_jod": 5000,
    "late_registration_penalty_jod": 50
  },
  "wives": {
    "arab_marriage_years": 3,
    "nonarab_marriage_years": 5,
    "fee_jod": 250,
    "service_minutes": 45,
    "remarriage_resets_clock": true
  },
  "unknown_inputs": {
    "nationality": null,
    "marriage_date": null,
    "remarriage_date": null,
    "minister_approval": null,
    "eligible_now": null
  },
  "route_documents": {
    "general": [
      "موافقة الوزير",
      "عدم محكومية وخلو أمراض",
      "استدعاء التخلي عن الجنسية من نسختين بحسب المواد",
      "صورة شخصية وجواز",
      "تسلسل الإقامة للمادة4 و12",
      "شهادات ميلاد الأولاد دون18"
    ],
    "wives": [
      "كتاب الموافقة الإلكتروني",
      "دفتر العائلة مضاف فيه الزوجة",
      "جواز الجنسية السابقة",
      "شهادة ميلاد أصلية",
      "صورتان",
      "الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور لحاملها"
    ]
  },
  "approval_dependencies": [
    "حضور شخصي وقرار الوزير والأمن للزوجات",
    "العام يتضمن مجلس الوزراء والعدل والصحة والإقامة واليمين كشركاء؛ لا تستبدل بالزواج",
    "المراجعة بعد رسالة الموافقة، ثم تدقيق ودفع وإجازة وطباعة وتسليم وإصدار وثائق جديدة"
  ]
}
```
