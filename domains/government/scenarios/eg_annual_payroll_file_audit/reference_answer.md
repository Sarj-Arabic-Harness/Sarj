# Private reference example

Author-created expected output, **not an API answer**. Source, Arabic and semantic review remain pending. The evaluated model never receives this file or the reference bundle.

[Exact reference artifact contents](reference_bundle.json) · [Machine-checkable expectations](expected_results.json)

## Required stage 1

### comparison.json

```json
{
  "cells_compared": 264,
  "nonempty_data_rows": 2,
  "differences": [],
  "normalization": "تحويل القيم الرقمية المخزنة إلى نص عشري مكافئ للمقارنة فقط؛ None في XLSX يقابل حقل CSV فارغاً لا الصفر. تحفظ النصوص والمسافات والمعرّفات كما هي."
}
```

### audit.md

# تدقيق التطابق والاتساق

قورنت 66 خانة في كل من صف العناوين وصف الأكواد وصفّي البيانات: 264 مقارنة. يوجد صفا بيانات غير فارغين فقط؛ الصفوف 5–7 فارغة. تتطابق القيم بين XLSX وCSV بعد معالجة الاختلاف بين الرقم المخزن والنص العشري المكافئ. لا يتحول الفراغ إلى صفر، ولا نحذف مسافات النصوص أو نختلق فرقاً من اختلاف نوع التخزين. يبقى الرقم القومي 30005201604768 والجواز A3456 والفراغ في حقل الهوية المقابل كما هي. [EG-ETA-ANNUAL-XLSX#p1:L1-L268] [EG-ETA-ANNUAL-CSV#p1:L1-L463]

التطابق لا يعني اتساق الأرقام الإقرارية. يظهر المرتب الأساسي 90000000000 مقابل إجمالي استحقاقات 100 ، وهو لا يشكل إجمالياً متسقاً مع المكونات الموجبة المعروضة. كذلك FUNDS_DUE=1000 وFUNDS_PAID=1000 وFUNDS_DIFF=1000 ، مع أن الطرح المباشر يعطي صفراً. هذه ملاحظات داخل العينة في النسختين، وليست أخطاء تحويل بينهما. لا نعرف قيمة راتب صحيحة بديلة أو تفسيراً معتمداً، ولا نصلح الأرقام بالتخمين. [EG-ETA-ANNUAL-XLSX#p1:L1-L268] [EG-ETA-ANNUAL-CSV#p1:L1-L463]

النسختان الأصليتان محفوظتان دون تغيير في البايتات. هذه عينات منشورة لنموذج 2024 برمز الفترة 24P1 ، وليست ملف موظفين قدمه المستخدم أو إقراراً صالحاً للتقديم اليوم. لم أرسل شيئاً ولم أدّع نجاح مدقق حكومي. [EG-ETA-ANNUAL-XLSX#p1:L1-L268] [EG-ETA-SALARY-FORMS#p1:L1-L193]


