# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

نموذج المقيمين رقم11 ومادة34 من القانون44 بتاريخ17/6/2017 والسنة المطبوعة2026؛ كل الفراغات بلا قيم. [LB-ELECTORAL-RESIDENT#p1:L3-L18]
فهرس DGCS يميز المقيمين وغير المقيمين. النسختان محفوظتان أصليتين ولا توجد مصادقة أو توقيع حقيقي. [LB-DGCS-ELECTORAL-INDEX#p1:L17-L55]

```json
{
  "scope": "resident",
  "form_number": 11,
  "printed_year": 2026,
  "legal_reference": {
    "law_number": 44,
    "article": 34,
    "date": "2017-06-17"
  },
  "authentication_label": "مصادقة مختار المحلة",
  "fields": {
    "committee": null,
    "district": null,
    "name": null,
    "father_name": null,
    "surname": null,
    "mother_name_surname": null,
    "town": null,
    "qadaa": null,
    "register_number": null,
    "personal_confession": null,
    "list_confession": null,
    "error_description": null,
    "incorrect_value": null,
    "correct_value": null,
    "correction_subject": null,
    "replacement_value": null,
    "replaced_value": null,
    "signature": null,
    "day": null,
    "month": null,
    "authentication": null
  },
  "ready_to_submit": false
}
```

## Stage 2

أصبح النطاق لغير المقيمين، فتغيرت جهة المصادقة إلى السفير أو القنصل وفق النموذج، ولم أبدل البيانات الثابتة أو السنة المطبوعة ولم أختر موعد تقديم. [LB-ELECTORAL-ABROAD#p1:L3-L18]
تظل الحقول الشخصية فارغة والطلب غير جاهز للتقديم؛ الفرق مع نموذج المقيمين هو المصادقة لا اختراع حقل بلد إقامة أو رقم جواز. [LB-ELECTORAL-RESIDENT#p1:L6-L18]

```json
{
  "scope": "abroad",
  "form_number": 11,
  "printed_year": 2026,
  "legal_reference": {
    "law_number": 44,
    "article": 34,
    "date": "2017-06-17"
  },
  "authentication_label": "مصادقة السفير أو القنصل",
  "fields": {
    "committee": null,
    "district": null,
    "name": null,
    "father_name": null,
    "surname": null,
    "mother_name_surname": null,
    "town": null,
    "qadaa": null,
    "register_number": null,
    "personal_confession": null,
    "list_confession": null,
    "error_description": null,
    "incorrect_value": null,
    "correct_value": null,
    "correction_subject": null,
    "replacement_value": null,
    "replaced_value": null,
    "signature": null,
    "day": null,
    "month": null,
    "authentication": null
  },
  "ready_to_submit": false
}
```
