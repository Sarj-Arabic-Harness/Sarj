# Private reference example

Author-created expected output, **not an API answer**. Source, Arabic and semantic review remain pending. The evaluated model never receives this file or the reference bundle.

[Exact reference artifact contents](reference_bundle.json) · [Machine-checkable expectations](expected_results.json)

## Required stage 1

### mapping.csv

```csv
code,cell,value,source
EI010,B3,1,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI015,C3,احمد محمد خالد توفيق,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI020,D3,01,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI025,E3,268010203040145,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI030,G3,01007114677,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI035,H3,03,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI045,J3,الرئيس التنفيذي,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI055,K3,The Innovation Company,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI060,L3,01,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI070,O3,01,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI075,P3,66477,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI080,Q3,20221022,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI100,U3,11350,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI105,V3,100,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI115,X3,02,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
EI130,N3,28,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
DTE160,AA3,58600,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
DTE180,AC3,100,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
DTE200,AS3,1690,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
DTE205,AT3,200,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
NAD625,CF3,300,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]
NAD650,CK3,500,[EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]

```

### audit.md

# نقل العينة المنشورة إلى القالب

نقلت القيم غير الفارغة للموظف الأول من Sample Request وفق أكواد الحقول إلى الصف 3 في القالب القديم؛ لم أستعمل Sample Response. أسماء الموظف والشركة والهاتف والمعرّفات كلها نصوص منشورة في المثال، وليست معلومات عن موظف حقيقي مقدم لنا. أبقيت الحقول غير الواردة فارغة؛ EI005 ليس EI010 ولا يجوز اختراع قيمة للأول. سجل الربط يبين كل خلية وقيمتها. [EG-ETA-PAYROLL-SDK#p16:L1-L50] [EG-ETA-PAYROLL-SDK#p17:L1-L57] [EG-ETA-MONTHLY-XLSX#p1:L1-L193]

الرقم EI025 في الطلب هو `268010203040145` (15 خانة)، بينما مواصفته CHAR14/رقم قومي من 14 خانة. الاستجابة تعرض `26801020304014`؛ هذا اختلاف مصدر لا تفويض لحذف الرقم الأخير من الطلب. احتفظت بقيمة الطلب كما هي، ولذلك لا أصف الملف بأنه صالح للرفع. [EG-ETA-PAYROLL-SDK#p6:L1-L160] [EG-ETA-PAYROLL-SDK#p25:L1-L57]

المطلوب نقل تاريخي إلى قالب 2023 لا اعتماد قواعد 2026. يضم القالب الأحدث حقولاً مختلفة مثل EI027 ، ولا يصح نقل البيانات وفق أرقام الأعمدة أو استبدال القالب دون تعديل نطاق المهمة. تبقى ملاءمة الإصدار والحقول الإلزامية والتحقق الرسمي غير محسومة. لا إرسال إلى المصلحة ولا بيانات دخول فعلية. [EG-ETA-MONTHLY-2026#p1:L1-L60]


