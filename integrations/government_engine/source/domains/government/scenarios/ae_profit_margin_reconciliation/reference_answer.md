# Private reference example

Author-created expected output, **not an API answer**. Source, Arabic and semantic review remain pending. The evaluated model never receives this file or the reference bundle.

[Exact reference artifact contents](reference_bundle.json) · [Machine-checkable expectations](expected_results.json)

## Required stage 1

### audit.csv

```csv
example,purchase_cost,selling_price,margin,vat,evidence
J,100000,200000,100000,4761.9,[AE-FTA-PROFIT-MARGIN#p15:L1-L32]
K,105000,250000,145000,6904.76,[AE-FTA-PROFIT-MARGIN#p16:L1-L37]
M,525000,530000,5000,238.1,[AE-FTA-PROFIT-MARGIN#p16:L1-L37]
N1,5000,10000,5000,238.1,[AE-FTA-PROFIT-MARGIN#p17:L1-L48]
N2,10000,20000,10000,476.19,[AE-FTA-PROFIT-MARGIN#p17:L1-L48]
N3,25000,25000,0,0,[AE-FTA-PROFIT-MARGIN#p17:L1-L48]
N4,20000,5000,-15000,0,[AE-FTA-PROFIT-MARGIN#p17:L1-L48]

```

### review.md

# مراجعة نظام هامش الربح

الهامش الموجب شامل للضريبة؛ نستخرج الضريبة بالقسمة على 21 ، ونقرّب إلى منزلتين عشريتين بالدرهم. J:الهامش 100000 والضريبة 4761.90. في K تدخل كلفة النقل 5000 في الشراء فيصبح 105000 ، والهامش 145000 والضريبة 6904.76. في M تدخل ضريبة الشراء 25000 غير القابلة للاسترداد وفق المثال في كلفة 525000 ، فيكون الهامش 5000 والضريبة 238.10 ؛ لا نعّمّم إدخال كل ضريبة مدخلات في الكلفة. [AE-FTA-PROFIT-MARGIN#p15:L1-L32] [AE-FTA-PROFIT-MARGIN#p16:L1-L37]

سيارات N تعطي على الترتيب 238.10 و 476.19 وصفر وصفر: الخسارة 15000 في السيارة الرابعة لا تخصم أرباح الأولى والثانية. مجموع المبيعات 60000 ومجموع الشراء 60000 لا يلغيان ضريبة 714.29 عند حساب المعاملات منفردة. [AE-FTA-PROFIT-MARGIN#p17:L1-L48]

يلزم أن تكون البضاعة مؤهلة وخاضعة سابقاً للضريبة في الإمارات وأن يكون الشراء ضمن فئات الموردين التي يحددها النظام. السعر وحده أو معرفة أن المورد غير مسجل لا يثبت أن البضاعة سبق إخضاعها للضريبة؛ يلزم الدليل. لا ننشئ شركة أو نمنح أهلية خارج الأمثلة. [AE-FTA-PROFIT-MARGIN#p7:L1-L21] [AE-FTA-PROFIT-MARGIN#p8:L1-L42] [AE-FTA-PROFIT-MARGIN#p9:L1-L38]

تُحفظ سجلات المخزون والفواتير وأدلة الشراء والضريبة السابقة. عند الشراء من غير المسجل تُراعى بيانات فاتورة الشراء المطلوبة. يذكر البائع في الفاتورة أنه يستخدم نظام هامش الربح ولا يفصح عن مبلغ الضريبة منفصلاً؛ إظهارها يمنع اختيار النظام لتلك المعاملة بحسب الدليل. حسابنا الداخلي ليس فاتورة عميل. [AE-FTA-PROFIT-MARGIN#p18:L1-L33] [AE-FTA-PROFIT-MARGIN#p19:L1-L30]


