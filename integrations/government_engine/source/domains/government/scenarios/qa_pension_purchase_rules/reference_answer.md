# Authored reference example

Reviewer/control material only. This is not an API answer, and it is never exposed by a tool. Equivalent correct content and evidence choices are accepted.

## Stage 1

### rules.json

```json
{
  "leave": {
    "employment_status": "على رأس عمله",
    "rate_percent": 21,
    "payment_days": 30,
    "max_instalment_years": 5,
    "salary_basis": "راتب حساب الاشتراك في تاريخ تقديم طلب الشراء",
    "documents": [
      "شهادة جهة العمل بمدد الإجازات غير المسددة",
      "شهادة راتب تفصيلية",
      "صورة بطاقة قطرية أو الأصل عند الحضور"
    ],
    "purpose": "إضافة مدة إجازة غير مسددة إلى الخدمة الفعلية"
  },
  "notional": {
    "employment_status": "انتهت خدمته",
    "minimum_age_years": 50,
    "minimum_actual_service_years": 20,
    "application_deadline_years": 1,
    "application_clock": "من الإبلاغ بانتهاء الخدمة على العنوان الوطني أو وسيلة تفيد العلم، لا مجرد تاريخ ترك العمل",
    "purchased_period": "فقط المدة المقررة لاستحقاق المعاش",
    "rate_percent": 21,
    "salary_basis": "الأعلى بين آخر راتب اشتراك بتاريخ طلب الشراء وراتب حساب المعاش",
    "payment_days": 30,
    "max_instalment_years": 5,
    "documents": [
      "شهادة الراتب",
      "صورة البطاقة القطرية أو أصلها عند الحضور"
    ]
  },
  "unknown_inputs": {
    "age": null,
    "actual_service": null,
    "leave_period": null,
    "salary": null,
    "pension_salary": null,
    "notice_date": null,
    "acceptance_letter_date": null,
    "personal_cost": null
  }
}
```

### parameters.csv

```csv
path,service_fee,rate_percent,payment_days,max_instalments_months
leave,0,21,30,60
notional,0,21,30,60
```

### review.md

```md
# قواعد شراء المدد
شراء الإجازة يخص المؤمن عليه على رأس العمل وإجازات دون راتب غير مسددة الاشتراك، ويختلف عن شراء مدة اعتبارية بعد انتهاء الخدمة. وثائق الإجازة تشمل شهادة جهة العمل بالمدة وشهادة راتب تفصيلية؛ الآخر شهادة الراتب، مع البطاقة القطرية وفق قناة التقديم في الحالتين. [QA-GRSIA-LEAVE#p1:L26-L36] [QA-GRSIA-NOTIONAL#p1:L26-L39]
في الاعتبارية العمر لا يقل عن 50 والخدمة الفعلية لا تقل عن 20 سنة، والشراء بقدر اللازم لاستحقاق المعاش؛ ليست عشرين سنة تُشترى ولا حقاً مفتوحاً لشراء مدة إضافية. مهلة الطلب سنة من الإبلاغ بانتهاء الخدمة لا من تاريخ القبول، والشرطان العمري والخدمي تراكميان. [QA-GRSIA-NOTIONAL#p1:L33-L38]
النسبة 21% في المسارين لكن أساس الراتب مختلف: راتب حساب الاشتراك عند طلب شراء الإجازة، وفي الاعتبارية الأعلى بين آخر راتب الاشتراك وراتب حساب المعاش وفق الصياغة المنشورة. لا تحدد البطاقتان وحدهما إجمالي تكلفة حالة أو قواعد كسور الشهور والفوائد. [QA-GRSIA-LEAVE#p1:L34-L36] [QA-GRSIA-NOTIONAL#p1:L37-L39]
المهلة النقدية 30 يوماً من إصدار كتاب القبول أو أقساط شهرية حتى خمس سنوات؛ 5×12=60 شهرًا تحويل وحدة فقط، لا ضمان قبول 60 قسطاً لشخص. «مجانية» تعني رسوم الخدمة، لا أن الاشتراكات المطلوبة صفر. لا يحول الزمن التقديري 5 أيام و50 دقيقة/4 أيام و55 دقيقة إلى مهلة سداد. [QA-GRSIA-LEAVE#p1:L35-L43] [QA-GRSIA-NOTIONAL#p1:L37-L46]
هذه قواعد البطاقتين المنشورتين في 14 يناير 2025؛ لا ملف مؤمن عليه ولا كشف راتب ولا حساب مبلغ شخصي. [QA-GRSIA-LEAVE#p1:L25-L26] [QA-GRSIA-NOTIONAL#p1:L25-L26]
```
