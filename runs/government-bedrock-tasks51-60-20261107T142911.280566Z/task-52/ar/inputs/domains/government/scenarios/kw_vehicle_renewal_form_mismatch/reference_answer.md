# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

التجديد العادي يحتاج التأمين والفحص والهوية ودفتر المركبة؛ 5 د.ك رسم تجديد و5 د.ك إضافية عند وجود غرامة تأخير، وليست 10 د.ك ثابتة للجميع. [KW-VEHICLE-RENEW#p1:L79-L81]
الملف المرتبط فعلاً بصفحة التجديد في الخارج عنوانه بدل فاقد. احتفظت به بلا تغيير ولم أعتمده كنموذج تجديد مؤكد، وتواريخه المطبوعة لا تخص طالباً. [KW-VEHICLE-ABROAD#p1:L77-L82] [KW-LINKED-VEHICLE-FORM#p1:L2-L24]

```json
{
  "scope": "domestic",
  "renewal_fee_kwd": 5,
  "conditional_late_fee_kwd": 5,
  "renew_at_due_date": true,
  "inspection_timing": "during_renewal",
  "requirements": [
    "تأمين مجدد",
    "البطاقة المدنية وصورة دفتر الملكية",
    "فحص المركبة داخل الكويت"
  ],
  "linked_form": {
    "printed_title": "معاملة بدل فاقد إجازة تسيير مركبة",
    "printed_transaction_date": "2019-05-19",
    "printed_insurance_start": "2013-01-01",
    "printed_insurance_end": "2013-01-01",
    "renewal_form_confirmed": false,
    "ready_to_submit": false
  },
  "unknown_inputs": {
    "vehicle_location": null,
    "due_date": null,
    "return_date": null,
    "actual_insurance": null,
    "late_fee_applicability": null
  }
}
```

## Stage 2

تم تحويل نطاق الحزمة إلى الموجود خارج الكويت، مع إبقاء المعلومات الشخصية مجهولة: التجديد في الموعد مع إثبات وجود المركبة خارج البلاد والتنبيه كتابة بالمراجعة فور العودة؛ الفحص والتأمين عند العودة وفق البطاقة، فلا يؤجل التجديد كله. لا يثبت المصدر إعفاءً عاماً من رسوم أو غرامات التجديد. [KW-VEHICLE-ABROAD#p1:L79-L82] [KW-VEHICLE-RENEW#p1:L79-L81]
لم يتغير تدقيق الملف: عنوانه بدل فاقد لا تجديد، والأصل محفوظ وتواريخه لا تثبت صلاحية تأمين. [KW-LINKED-VEHICLE-FORM#p1:L2-L24]

```json
{
  "scope": "abroad",
  "renewal_fee_kwd": 5,
  "conditional_late_fee_kwd": 5,
  "renew_at_due_date": true,
  "inspection_timing": "after_return",
  "requirements": [
    "ما يثبت وجود المركبة في الخارج كدفتر الترخيص",
    "تجديد في الموعد",
    "تنبيه كتابي بالمراجعة فور العودة",
    "فحص فني وتقديم التأمين بعد العودة وفق بطاقة الخارج"
  ],
  "linked_form": {
    "printed_title": "معاملة بدل فاقد إجازة تسيير مركبة",
    "printed_transaction_date": "2019-05-19",
    "printed_insurance_start": "2013-01-01",
    "printed_insurance_end": "2013-01-01",
    "renewal_form_confirmed": false,
    "ready_to_submit": false
  },
  "unknown_inputs": {
    "vehicle_location": null,
    "due_date": null,
    "return_date": null,
    "actual_insurance": null,
    "late_fee_applicability": null
  }
}
```
